import logging
import curl_cffi
from typing import Dict, Optional, Any, Literal
from config import IMPERSONATE


class HttpHandler:
    def __init__(self, timeout: int = 30):
        self.timeout = timeout
        self.session = curl_cffi.Session(impersonate=IMPERSONATE)

    def send_request(
            self,
            url: str,
            method: Literal['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'HEAD', 'TRACE', 'PATCH', 'QUERY'] = 'GET',
            params: Optional[Dict[str, str]] = None,
            headers: Optional[Dict[str, str]] = None,
            body: Optional[str] = None
    ) -> Dict[str, Any]:
        try:
            request_args = {
                'url': url,
                'params': params,
                'headers': headers or {},
                'timeout': self.timeout
            }

            if method.upper() in ['POST', 'PUT', 'PATCH', 'DELETE'] and body:
                request_args['data'] = body

            response = self.session.request(method, **request_args)

            result = {
                'status_code': response.status_code,
                'body': response.text,
                'headers': dict(response.headers),
                'success': response.ok,
                'error': ''
            }

            return result

        except curl_cffi.exceptions.Timeout:
            logging.error(f'request_timeout {url=}')
            return {
                'status_code': 408,
                'body': '',
                'headers': {},
                'success': False,
                'error': f'Request timeout after {self.timeout} seconds'
            }

        except curl_cffi.exceptions.ConnectionError as e:
            logging.error(f'connection_error {url=}, error={e}')
            return {
                'status_code': 503,
                'body': '',
                'headers': {},
                'success': False,
                'error': f'Connection error: {str(e)}'
            }

        except Exception as e:
            logging.error(f'unexpected_error {url=}, error={e}')
            return {
                'status_code': 500,
                'body': '',
                'headers': {},
                'success': False,
                'error': f'Unexpected error: {str(e)}'
            }

    def __del__(self):
        if hasattr(self, 'session'):
            self.session.close()
