document.addEventListener('DOMContentLoaded', () => {
    const questionList = document.getElementById('questionList');
    const searchInput = document.getElementById('searchInput');
    const questionTitle = document.getElementById('questionTitle');
    const contentBody = document.getElementById('contentBody');
    const contentHeader = document.getElementById('contentHeader');
    const totalQuestions = document.getElementById('totalQuestions');
    
    let allQuestions = [];
    let activeQuestionId = null;

    async function loadSidebar() {
        try {
            const response = await fetch('/api/questions');
            allQuestions = await response.json();
            totalQuestions.textContent = allQuestions.length;
            renderSidebar(allQuestions);
        } catch (error) {
            console.error('Error loading questions:', error);
        }
    }

    function renderSidebar(questions) {
        questionList.innerHTML = '';
        questions.forEach(q => {
            const li = document.createElement('li');
            li.textContent = q.question;
            li.dataset.id = q.id;
            if (q.id === activeQuestionId) {
                li.classList.add('active');
            }
            li.addEventListener('click', () => selectQuestion(q.id));
            questionList.appendChild(li);
        });
    }

    searchInput.addEventListener('input', (e) => {
        const searchTerm = e.target.value.toLowerCase();
        const filtered = allQuestions.filter(q => 
            q.question.toLowerCase().includes(searchTerm)
        );
        renderSidebar(filtered);
    });

    async function selectQuestion(id) {
        activeQuestionId = id;
        
        document.querySelectorAll('.question-list li').forEach(li => {
            li.classList.toggle('active', parseInt(li.dataset.id) === id);
        });

        try {
            const response = await fetch(`/api/question/${id}`);
            const data = await response.json();
            renderContent(data);
        } catch (error) {
            console.error('Error loading question details:', error);
        }
    }

    function renderContent(data) {
        questionTitle.textContent = data.question;
        contentHeader.style.display = 'block';
        
        let html = '';

        // Answer Section
        if (data.answer) {
            html += `
                <div class="card">
                    <h3><i class="fas fa-lightbulb"></i> Answer</h3>
                    <p>${formatText(data.answer)}</p>
                </div>
            `;
        }

        // Example Section with Prompt and Output
        if (data.example_prompt || data.example_output) {
            html += `
                <div class="card">
                    <h3><i class="fas fa-bookmark"></i> Example</h3>
                    <div class="example-container">
                        ${data.example_prompt ? `
                            <div class="example-section">
                                <div class="example-label">
                                    <i class="fas fa-sign-in-alt"></i> Prompt
                                </div>
                                <div class="example-content">${formatText(data.example_prompt)}</div>
                            </div>
                        ` : ''}
                        ${data.example_output ? `
                            <div class="example-section">
                                <div class="example-label">
                                    <i class="fas fa-sign-out-alt"></i> Output
                                </div>
                                <div class="example-content">${formatText(data.example_output)}</div>
                            </div>
                        ` : ''}
                    </div>
                </div>
            `;
        }

        // Code Example Section
        if (data.code_example) {
            html += `
                <div class="card">
                    <h3><i class="fas fa-code"></i> Code Example</h3>
                    <div class="code-container">
                        <div class="code-header">
                            <span>Python</span>
                            <button class="copy-btn" onclick="copyCode(this)">
                                <i class="fas fa-copy"></i> Copy Code
                            </button>
                        </div>
                        <pre><code>${escapeHtml(data.code_example)}</code></pre>
                    </div>
                </div>
            `;
        }

        // Interview Tip Section
        if (data.interview_tip) {
            html += `
                <div class="card">
                    <h3><i class="fas fa-star"></i> Interview Tip</h3>
                    <p>${formatText(data.interview_tip)}</p>
                </div>
            `;
        }

        // Related Topics Section
        if (data.related_topics && data.related_topics.length > 0) {
            html += `
                <div class="card">
                    <h3><i class="fas fa-link"></i> Related Topics</h3>
                    <div class="topics-list">
                        ${data.related_topics.map(topic => `<span class="topic-tag">${topic}</span>`).join('')}
                    </div>
                </div>
            `;
        }

        // Action Buttons
        html += `
            <div class="action-buttons">
                ${data.reference_url ? `
                    <a href="${data.reference_url}" target="_blank" rel="noopener noreferrer" class="btn btn-primary">
                        <i class="fas fa-external-link-alt"></i> Reference
                    </a>
                ` : ''}
                ${data.learn_more_url ? `
                    <a href="${data.learn_more_url}" target="_blank" rel="noopener noreferrer" class="btn btn-secondary">
                        <i class="fas fa-info-circle"></i> Learn More
                    </a>
                ` : ''}
            </div>
        `;

        contentBody.innerHTML = html;
    }

    function formatText(text) {
        if (!text) return '';
        return escapeHtml(text).replace(/\n/g, '<br>');
    }

    function escapeHtml(text) {
        if (!text) return '';
        const map = { 
            '&': '&amp;', 
            '<': '&lt;', 
            '>': '&gt;', 
            '"': '&quot;', 
            "'": '&#039;' 
        };
        return text.replace(/[&<>"']/g, m => map[m]);
    }

    loadSidebar();
});

function copyCode(btn) {
    const codeContainer = btn.closest('.code-container');
    const codeBlock = codeContainer.querySelector('code');
    const text = codeBlock.textContent;
    
    navigator.clipboard.writeText(text).then(() => {
        const originalHTML = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-check"></i> Copied!';
        btn.classList.add('copied');
        
        setTimeout(() => {
            btn.innerHTML = originalHTML;
            btn.classList.remove('copied');
        }, 2000);
    }).catch(err => {
        console.error('Failed to copy text: ', err);
    });
}