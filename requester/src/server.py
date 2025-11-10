import os
import sys
import grpc
import signal
import logging
from concurrent import futures
from datetime import datetime
from http_handler import HttpHandler
from config import GRPC_PORT, LOG_LEVEL, MAX_WORKERS

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'generated'))

import service_pb2
import service_pb2_grpc


class HttpProxyService(service_pb2_grpc.HttpProxyServicer):
    def __init__(self):
        self.http_handler = HttpHandler()
        logging.info("HttpProxyService initialized")

    def SendRequest(self, request, context):
        start_time = datetime.now()

        logging.info(
            f'received_request\n{request.url=}\n{request.method=}\n{request.params=}\n{request.body=}'
        )

        try:
            http_params = {
                'url': request.url,
                'params': dict(request.params) if request.params else None,
                'headers': dict(request.headers) if request.headers else None,
                'method': request.method or 'GET',
                'body': request.body if request.body else None
            }

            response = self.http_handler.send_request(**http_params)

            grpc_response = service_pb2.HttpResponse(
                status_code=response['status_code'],
                body=response['body'],
                success=response['success'],
                error=response.get('error', '')
            )

            # add headers to response
            for key, value in response.get('headers', {}).items():
                grpc_response.headers[key] = value

            elapsed = (datetime.now() - start_time).total_seconds()
            logging.info(
                f'request_completed\n{response["status_code"]=}\n{response["success"]=}\n{elapsed=}\n{response["body"]=}'
            )

            return grpc_response

        except Exception as e:
            logging.error(f'request_failed\nerror={e}\n{request.url=}')

            return service_pb2.HttpResponse(
                status_code=500,
                body='',
                success=False,
                error=f'Internal server error: {str(e)}'
            )


def serve():
    server = grpc.server(
        futures.ThreadPoolExecutor(max_workers=MAX_WORKERS),
        options=[
            ('grpc.max_send_message_length', 50 * 1024 * 1024),  # 50MB
            ('grpc.max_receive_message_length', 50 * 1024 * 1024),  # 50MB
        ]
    )

    service_pb2_grpc.add_HttpProxyServicer_to_server(
        HttpProxyService(), server
    )

    server.add_insecure_port(f'[::]:{GRPC_PORT}')

    server.start()
    logging.warning(f"gRPC server started on port {GRPC_PORT}")

    def signal_handler(sig, frame):
        logging.warning("Shutting down server...")
        server.stop(grace=5)
        sys.exit(0)

    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    server.wait_for_termination()


if __name__ == '__main__':
    logging.basicConfig(level=LOG_LEVEL)
    serve()
