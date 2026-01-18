from waitress import serve
from app import create_app, db
import socket

app = create_app()

def get_ip_address():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # doesn't even have to be reachable
        s.connect(('10.255.255.255', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

if __name__ == "__main__":
    hostname = socket.gethostname()
    ip_address = get_ip_address()
    port = 8080
    
    print(f"======================================================================")
    print(f"   بداية تشغيل الخادم - إبرة وخيط")
    print(f"======================================================================")
    print(f" * يعمل الآن على جهاز الكمبيوتر هذا: {hostname}")
    print(f" * للدخول من المتصفح في هذا الجهاز: http://localhost:{port}")
    print(f" * للدخول من الموبايل أو أي جهاز آخر:")
    print(f"   ---> http://{hostname}:{port}")
    print(f"   ---> (أو باستخدام الآي بي: http://{ip_address}:{port})")
    print(f"======================================================================")
    
    serve(app, host='0.0.0.0', port=port)
