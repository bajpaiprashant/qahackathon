document.addEventListener('DOMContentLoaded', () => {
    // Elements
    const form = document.getElementById('config-form');
    const appNameInput = document.getElementById('app_name');
    const baseUrlInput = document.getElementById('base_url');
    const btnSave = document.getElementById('btn-save');
    const saveLoader = document.getElementById('save-loader');
    const saveStatus = document.getElementById('save-status');
    const reqFileInput = document.getElementById('requirements_file');
    const envFileInput = document.getElementById('env_file');
    
    const btnRun = document.getElementById('btn-run');
    const btnStop = document.getElementById('btn-stop');
    const terminal = document.getElementById('terminal');
    const btnClear = document.getElementById('btn-clear');
    const agentStatus = document.getElementById('agent-status');
    const statusIndicator = document.querySelector('.status-indicator');

    let currentConfigFile = null;
    let eventSource = null;

    // Enable/Disable generate button based on required fields
    const toggleSaveBtn = () => {
        btnSave.disabled = !(appNameInput.value.trim() && baseUrlInput.value.trim());
    };
    appNameInput.addEventListener('input', toggleSaveBtn);
    baseUrlInput.addEventListener('input', toggleSaveBtn);

    // Update File UI text
    const updateFileCustom = (input) => {
        const nextSpan = input.nextElementSibling;
        if(input.files.length > 0) {
            nextSpan.textContent = input.files[0].name;
            nextSpan.style.color = 'var(--text-main)';
            nextSpan.style.borderColor = 'var(--accent)';
        } else {
            nextSpan.textContent = input.id === 'env_file' ? 'Upload .env file' : 'Upload Doc/JSON';
            nextSpan.style.color = '';
            nextSpan.style.borderColor = '';
        }
    };
    reqFileInput.addEventListener('change', () => updateFileCustom(reqFileInput));
    envFileInput.addEventListener('change', () => updateFileCustom(envFileInput));

    // Handle Form Submit
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        const formData = new FormData(form);
        
        btnSave.disabled = true;
        saveLoader.classList.remove('hidden');
        saveStatus.textContent = 'Generating config...';
        saveStatus.style.color = 'var(--text-muted)';
        
        try {
            const res = await fetch('/api/config', {
                method: 'POST',
                body: formData
            });
            const data = await res.json();
            
            if (data.status === 'success') {
                currentConfigFile = data.config_file;
                saveStatus.textContent = 'Configuration Ready!';
                saveStatus.style.color = 'var(--success)';
                btnRun.disabled = false;
                appendLog(`Configuration saved: ${data.config_file}\n`, 'system');
            } else {
                saveStatus.textContent = 'Failed to create config';
                saveStatus.style.color = 'var(--danger)';
            }
        } catch (err) {
            console.error(err);
            saveStatus.textContent = 'Error connecting to server';
            saveStatus.style.color = 'var(--danger)';
        } finally {
            saveLoader.classList.add('hidden');
            btnSave.disabled = false;
        }
    });

    // Logging Utility
    const appendLog = (text, type = 'normal') => {
        const line = document.createElement('div');
        line.className = `log-line ${type}`;
        
        // Very basic coloring
        if(text.includes('FAIL') || text.includes('error')) line.classList.add('error');
        if(text.includes('WARNING')) line.classList.add('warning');
        if(text.includes('success')) line.classList.add('success');
        
        line.textContent = text;
        terminal.appendChild(line);
        terminal.scrollTop = terminal.scrollHeight;
    };

    btnClear.addEventListener('click', () => {
        terminal.innerHTML = '<div class="log-line system">Terminal cleared.</div>';
    });

    // Stop execution
    btnStop.addEventListener('click', async () => {
        try {
            await fetch('/api/stop', { method: 'POST' });
            setAgentState('idle');
        } catch (err) {
            console.error(err);
        }
    });

    // Run execution
    btnRun.addEventListener('click', async () => {
        if (!currentConfigFile) return;
        
        setAgentState('running');
        appendLog(`--- Starting run with config: ${currentConfigFile} ---`, 'system');
        
        const mode = document.getElementById('mode-select').value;
        const fd = new FormData();
        fd.append('config_file', currentConfigFile);
        fd.append('mode', mode);

        appendLog(`--- Mode: ${mode === 'claude' ? 'Claude CLI (no direct API)' : 'Anthropic API'} ---`, 'system');

        try {
            const res = await fetch('/api/run', { method: 'POST', body: fd });
            const data = await res.json();
            if(data.status !== 'success') {
                appendLog(`Error: ${data.message}`, 'error');
                setAgentState('idle');
            }
        } catch (err) {
            appendLog(`Failed to start run: ${err.message}`, 'error');
            setAgentState('idle');
        }
    });

    // State management
    const setAgentState = (state) => {
        if (state === 'running') {
            btnRun.disabled = true;
            btnStop.disabled = false;
            statusIndicator.classList.add('running');
            agentStatus.textContent = 'Running';
        } else {
            btnRun.disabled = false;
            btnStop.disabled = true;
            statusIndicator.classList.remove('running');
            agentStatus.textContent = 'Idle';
        }
    }

    // Connect to SSE for logs
    const connectLogsStream = () => {
        eventSource = new EventSource('/api/logs');
        eventSource.onmessage = (event) => {
            const data = JSON.parse(event.data);
            if (data.text) {
                appendLog(data.text.trimEnd());
                
                // Hacky way to detect when workflow complete based on python script output
                if (data.text.includes('Workflow complete.') || data.text.includes('Subprocess terminated')) {
                    setAgentState('idle');
                }
            }
        };
        eventSource.onerror = () => {
            // Reconnect logic handled by EventSource automatically
        };
    };

    connectLogsStream();
});
