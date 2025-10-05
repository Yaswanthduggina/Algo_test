const problemSelect = document.getElementById('problem-select');
const algorithmSelect = document.getElementById('algorithm-select');
const runButton = document.getElementById('run-button');
const resultsContainer = document.getElementById('results');

// Fetch and populate the list of problem IDs
async function fetchProblems() {
    try {
        // The API endpoint is now relative to the root URL
        const response = await fetch('/api/problems');
        const problemIds = await response.json();
        
        problemIds.slice(0, 10).forEach(id => {
            const option = document.createElement('option');
            option.value = id;
            option.textContent = `Problem ID: ${id}`;
            problemSelect.appendChild(option);
        });
    } catch (error) {
        resultsContainer.innerHTML = `<p style="color:red;">Error fetching problems. Is the backend server running?</p>`;
        console.error('Error fetching problems:', error);
    }
}

// Run the selected algorithm and display results
async function runAlgorithm() {
    const problemId = problemSelect.value;
    const algorithm = algorithmSelect.value;
    
    if (!problemId) {
        resultsContainer.innerHTML = '<p style="color:red;">Please select a problem.</p>';
        return;
    }
    
    resultsContainer.innerHTML = '<p>Running algorithm...</p>';
    runButton.disabled = true;
    
    try {
        const response = await fetch('/api/run_algorithm', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ problemId, algorithm })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            resultsContainer.innerHTML = `
                <div class="result-item">
                    <h3>${algorithm.toUpperCase()} Algorithm</h3>
                    <p><strong>Total Value:</strong> ${data.totalValue}</p>
                    <p><strong>Runtime:</strong> ${data.runtime} seconds</p>
                    <p><strong>Solution:</strong> [${data.solution.join(', ')}]</p>
                </div>
            `;
        } else {
            resultsContainer.innerHTML = `<p style="color:red;">Error: ${data.error}</p>`;
        }
    } catch (error) {
        resultsContainer.innerHTML = `<p style="color:red;">Error connecting to the server.</p>`;
        console.error('Error:', error);
    } finally {
        runButton.disabled = false;
    }
}

// Event Listeners
runButton.addEventListener('click', runAlgorithm);
window.onload = fetchProblems;