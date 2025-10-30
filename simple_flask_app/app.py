import logging
from flask import Flask, jsonify, render_template_string

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

TEMPLATE = '''
<!doctype html>
<title>Simple Flask on Azure</title>
<h1>Simple Flask App</h1>
<p>This is a minimal Flask app ready for Azure deployment.</p>
<p>Visit <a href="/api/health">/api/health</a> for health JSON.</p>
'''

@app.route('/')
def index():
    logger.info('Handling request to /')
    return render_template_string(TEMPLATE)

@app.route('/api/health')
def health():
    logger.info('Handling request to /api/health')
    return jsonify(status='ok')

if __name__ == '__main__':
    try:
        logger.info('Starting Flask server on port 5000...')
        # For local development only. Use a proper WSGI server in production.
        app.run(host='127.0.0.1', port=5000, debug=False, use_reloader=False)
    except Exception as e:
        logger.error(f'Error starting server: {e}')
        raise
