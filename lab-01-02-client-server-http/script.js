const statusBox = document.getElementById('http-status');
const payloadBox = document.getElementById('http-payload');
const btnSample = document.getElementById('btn-get-sample');
const btnMissing = document.getElementById('btn-get-missing');
const btnHeaders = document.getElementById('btn-show-headers');

let lastTransaction = null;

async function runRequest(url, method = 'GET') {
  const startedAt = performance.now();
  statusBox.textContent = `Sending ${method} ${url}...`;

  try {
    const response = await fetch(url, {
      method,
      headers: {
        'Accept': 'application/json',
        'X-Lab-Client': 'IWT-Lab-01-02'
      }
    });
    const elapsedMs = (performance.now() - startedAt).toFixed(1);
    const headersObj = {};
    response.headers.forEach((value, key) => {
      headersObj[key] = value;
    });

    const rawText = await response.text();
    let parsedBody = rawText;
    try {
      parsedBody = JSON.parse(rawText);
    } catch {
      // Leave plain text or HTML error response as text
    }

    lastTransaction = {
      request: {
        method,
        url: new URL(url, window.location.href).href,
        userAgent: navigator.userAgent
      },
      response: {
        status: response.status,
        statusText: response.statusText || (response.ok ? 'OK' : 'Not Found'),
        durationMs: Number(elapsedMs),
        headers: headersObj
      },
      body: parsedBody
    };

    statusBox.textContent = `HTTP ${response.status} ${lastTransaction.response.statusText} (${elapsedMs} ms)`;
    payloadBox.textContent = JSON.stringify(lastTransaction, null, 2);
  } catch (error) {
    statusBox.textContent = `Network or file:// restriction: ${error.message}. Serve via local HTTP server (e.g., python3 -m http.server) to inspect live HTTP requests.`;
    payloadBox.textContent = JSON.stringify({ error: error.message }, null, 2);
  }
}

btnSample.addEventListener('click', () => runRequest('./sample-data.json'));
btnMissing.addEventListener('click', () => runRequest('./non-existent-endpoint.json'));
btnHeaders.addEventListener('click', () => {
  if (!lastTransaction) {
    statusBox.textContent = 'Trigger a GET request first to inspect captured transaction details.';
    return;
  }
  statusBox.textContent = `Last request: ${lastTransaction.request.method} -> HTTP ${lastTransaction.response.status}`;
  payloadBox.textContent = JSON.stringify(lastTransaction.response, null, 2);
});
