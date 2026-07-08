from flask import Flask, render_template, jsonify
import pdfplumber
import re
import os

app = Flask(__name__)

QUESTIONS_DATA = []

def extract_url(text):
    """Extracts URLs from text, handling line breaks and whitespace."""
    if not text:
        return ""
    clean_text = re.sub(r'\s+', '', text)
    match = re.search(r'https?://[^\s]+', clean_text)
    if match:
        return match.group(0)
    match = re.search(r'www\.[^\s]+', clean_text)
    if match:
        return match.group(0)
    return ""

def clean_section_text(text):
    """Clean section text by removing trailing section markers."""
    if not text:
        return ""
    # Remove trailing section markers like "Example:", "Code Example:", etc.
    text = re.sub(r'\s*(Example:\s*)$', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*(Code Example:\s*)$', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*(Interview Tip:\s*)$', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*(Reference:\s*)$', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*(Learn More:\s*)$', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s*(Related Topics:\s*)$', '', text, flags=re.IGNORECASE)
    return text.strip()

def parse_example_section(text):
    """Parse example section into Prompt and Output."""
    if not text:
        return {"prompt": "", "output": ""}
    
    prompt = ""
    output = ""
    
    # Look for Prompt: and Output: markers
    prompt_match = re.search(r'Prompt:\s*(.*?)(?=Output:|$)', text, re.DOTALL | re.IGNORECASE)
    output_match = re.search(r'Output:\s*(.*?)(?=Code Example:|$)', text, re.DOTALL | re.IGNORECASE)
    
    if prompt_match:
        prompt = prompt_match.group(1).strip()
    if output_match:
        output = output_match.group(1).strip()
    
    # If no markers found, treat entire text as prompt
    if not prompt and not output:
        # Try to split by lines
        lines = text.strip().split('\n')
        if lines:
            prompt = lines[0].strip()
            if len(lines) > 1:
                output = '\n'.join(lines[1:]).strip()
    
    return {"prompt": prompt, "output": output}

def parse_pdf(file_path):
    """Parses the PDF and extracts structured question data."""
    questions = []
    try:
        with pdfplumber.open(file_path) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text(x_tolerance=3, y_tolerance=3)
                if page_text:
                    text += page_text + "\n"
                    
        # Find all occurrences of 'Question:' at the start of a line
        q_starts = [m.start() for m in re.finditer(r'(?im)^\s*Question\s*:', text)]
        
        if not q_starts:
            q_starts = [m.start() for m in re.finditer(r'Question\s*:', text, re.IGNORECASE)]
            
        for i, start_idx in enumerate(q_starts):
            end_idx = q_starts[i+1] if i+1 < len(q_starts) else len(text)
            block = text[start_idx:end_idx]
            
            markers = {
                'Question': r'Question\s*:',
                'Answer': r'Answer\s*:',
                'Example': r'Example\s*:',
                'Code Example': r'Code Example\s*:',
                'Interview Tip': r'Interview Tip\s*:',
                'Reference': r'Reference\s*:',
                'Learn More': r'Learn More\s*:',
                'Related Topics': r'Related Topics\s*:'
            }
            
            found_markers = []
            for key, pattern in markers.items():
                match = re.search(pattern, block, re.IGNORECASE)
                if match:
                    found_markers.append((match.end(), key))
                    
            found_markers.sort(key=lambda x: x[0])
            
            parsed_block = {}
            for j, (content_start, key) in enumerate(found_markers):
                content_end = found_markers[j+1][0] if j+1 < len(found_markers) else len(block)
                content = block[content_start:content_end].strip()
                parsed_block[key] = content
                
            # Clean question title - remove "Answer:" if it's there
            question_text = parsed_block.get('Question', 'Unknown Question').strip()
            question_text = re.sub(r'\s*Answer:\s*$', '', question_text, flags=re.IGNORECASE)
            
            # Clean answer text
            answer_text = clean_section_text(parsed_block.get('Answer', ''))
            
            # Parse example section
            example_data = parse_example_section(parsed_block.get('Example', ''))
            
            # Extract code example - clean it up
            code_example = parsed_block.get('Code Example', '')
            if code_example:
                # Remove extra blank lines
                code_example = re.sub(r'\n\s*\n\s*\n', '\n\n', code_example)
                code_example = code_example.strip()
            
            ref_url = extract_url(parsed_block.get('Reference', ''))
            learn_more_url = extract_url(parsed_block.get('Learn More', ''))
            
            related_topics = []
            if 'Related Topics' in parsed_block:
                topics = re.split(r'\n|,', parsed_block['Related Topics'])
                related_topics = [t.strip() for t in topics if t.strip()]
                
            questions.append({
                'id': i,
                'question': question_text,
                'answer': answer_text,
                'example_prompt': example_data['prompt'],
                'example_output': example_data['output'],
                'code_example': code_example,
                'interview_tip': clean_section_text(parsed_block.get('Interview Tip', '')),
                'reference_url': ref_url,
                'learn_more_url': learn_more_url,
                'related_topics': related_topics
            })
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        
    return questions

def get_dummy_data():
    """Provides fallback data if the PDF is not found."""
    return [
        {
            'id': 0,
            'question': 'What is Zero-Shot Prompting?',
            'answer': 'Zero-Shot Prompting means asking an AI model to perform a task without providing examples.',
            'example_prompt': 'Translate the following text to French:\n"Hello World"',
            'example_output': 'Bonjour le monde',
            'code_example': '''response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role":"user","content":"Translate Hello World to French"}
    ]
)''',
            'interview_tip': 'Mention that zero-shot prompting relies entirely on the model\'s pre-trained knowledge.',
            'reference_url': 'https://platform.openai.com/docs/guides/prompt-engineering',
            'learn_more_url': 'https://platform.openai.com/docs',
            'related_topics': ['Few-Shot Prompting', 'Chain of Thought Prompting']
        }
    ]

def load_data():
    global QUESTIONS_DATA
    pdf_path = 'interview_questions.pdf'
    if os.path.exists(pdf_path):
        print(f"Found {pdf_path}. Parsing...")
        QUESTIONS_DATA = parse_pdf(pdf_path)
        if not QUESTIONS_DATA:
            print("No questions parsed from PDF. Loading dummy data.")
            QUESTIONS_DATA = get_dummy_data()
        else:
            print(f"Successfully parsed {len(QUESTIONS_DATA)} questions.")
    else:
        print(f"{pdf_path} not found. Loading dummy data for demonstration.")
        QUESTIONS_DATA = get_dummy_data()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/questions')
def get_questions():
    return jsonify([{'id': q['id'], 'question': q['question']} for q in QUESTIONS_DATA])

@app.route('/api/question/<int:q_id>')
def get_question(q_id):
    for q in QUESTIONS_DATA:
        if q['id'] == q_id:
            return jsonify(q)
    return jsonify({'error': 'Question not found'}), 404

if __name__ == '__main__':
    load_data()
    app.run(debug=True)