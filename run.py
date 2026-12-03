import sys
import os

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if _BASE_DIR not in sys.path:
    sys.path.insert(0, _BASE_DIR)

# Ensure UTF-8 output on Windows consoles (safe on serverless runtimes like Vercel)
if os.name == 'nt':
    try:
        if hasattr(sys.stdout, 'reconfigure'):
            sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        if hasattr(sys.stderr, 'reconfigure'):
            sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

try:
    from app import create_app
    from app.config import Config
    app = create_app()
except Exception:
    if __name__ == '__main__':
        raise
    import traceback
    _startup_trace = traceback.format_exc()
    try:
        _files = sorted(os.listdir(_BASE_DIR))
    except Exception:
        _files = []
    _payload = f"STARTUP ERROR:\n{_startup_trace}\nFILES IN {_BASE_DIR}: {_files}\n".encode('utf-8')

    def app(environ, start_response):
        start_response('500 Internal Server Error', [('Content-Type', 'text/plain; charset=utf-8')])
        return [_payload]

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "0.0.0.0")
    
    print("=" * 60)
    print("School Attendance Automation Web App (Flask + SQLite)")
    print(f"Timezone: Asia/Kolkata (IST)")
    print(f"Secret Setup Key: {Config.SETUP_KEY}")
    print(f"Running on: http://127.0.0.1:{port}")
    print("=" * 60)
    
    if '--prod' in sys.argv or os.environ.get("ENV") == "production":
        from waitress import serve
        print("Starting Production Server with Waitress (64 threads, 1000 connections) on port", port)
        serve(app, host=host, port=port, threads=64, connection_limit=1000, backlog=512, channel_timeout=60)
    else:
        print("Starting Development Server on port", port)
        app.run(host=host, port=port, debug=True)
