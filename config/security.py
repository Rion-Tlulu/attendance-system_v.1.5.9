"""本番用ブラウザーセキュリティヘッダー。"""

from django.utils.cache import add_never_cache_headers


class ContentSecurityPolicyMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        # エラー画面も利用者名や通知件数を含み得る。
        if response.status_code >= 400:
            add_never_cache_headers(response)
        response["Content-Security-Policy"] = (
            "default-src 'self'; "
            "base-uri 'self'; form-action 'self'; object-src 'none'; "
            "frame-ancestors 'none'; "
            "script-src 'self'; "
            "style-src 'self' https://fonts.googleapis.com https://cdn.jsdelivr.net; "
            "font-src 'self' https://fonts.gstatic.com https://cdn.jsdelivr.net; "
            "img-src 'self' data:; connect-src 'self'"
        )
        return response
