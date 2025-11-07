from flask import request, Response, Flask
from service import KimiService, WenxinService
import tools
import message as msg
app = Flask(__name__)
@app.route("/")
def home():
    return "Hello, Geo API!"

@app.route("/api/v1/wenxinyiyan/", methods=["GET"])
def wenxinyiyan():
    try:
        params = request.args
        message = params.get("message", "")
        thinking_enabled_str = params.get("thinking_enabled", "")
        search_enabled_str = params.get("search_enabled", "")
        if message.strip() == "":
            return {'code': 400, 'message': msg.message_cant_be_empty}
        if thinking_enabled_str.strip():
            thinking_enabled = int(thinking_enabled_str)
        else:
            thinking_enabled = 1
        if search_enabled_str.strip():
            search_enabled = int(search_enabled_str)
        else:
            search_enabled = 0
        wenxin_service = WenxinService()
        # Response(streamer.stream_chunks(), content_type='application/octet-stream')
        return Response(wenxin_service.chat(message, thinking_enabled, search_enabled),
                        content_type='text/html; charset=utf-8')
    except Exception as e:
        return {'code': 400, 'message': str(e)}


@app.route("/api/v1/kimi/", methods=["GET"])
def kimi():
    try:
        params = request.args
        message = params.get("message", "")
        thinking_enabled_str = params.get("thinking_enabled", "")
        search_enabled_str = params.get("search_enabled", "")
        if message.strip() == "":
            return {'code': 400, 'message': msg.message_cant_be_empty}
        if thinking_enabled_str.strip():
            thinking_enabled = int(thinking_enabled_str)
        else:
            thinking_enabled = 1
        if search_enabled_str.strip():
            search_enabled = int(search_enabled_str)
        else:
            search_enabled = 0
        kimi_service = KimiService()
        # Response(streamer.stream_chunks(), content_type='application/octet-stream')
        return Response(kimi_service.chat(message, thinking_enabled, search_enabled), content_type='text/html; charset=utf-8')
    except Exception as e:
        return {'code': 400, 'message': str(e)}


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)