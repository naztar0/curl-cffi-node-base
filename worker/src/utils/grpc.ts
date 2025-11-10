import grpc from '@grpc/grpc-js';
import protoLoader from '@grpc/proto-loader';
import path from 'path';
import { fileURLToPath } from 'node:url';
import * as config from '@/config';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const PROTO_PATH = path.join(__dirname, '..', '..', 'protos', 'service.proto');

const packageDefinition = protoLoader.loadSync(PROTO_PATH, {
  keepCase: true,
  longs: String,
  enums: String,
  defaults: true,
  oneofs: true
});

interface Request {
  url: string;
  method?: string;
  params?: Record<string, string | number>;
  headers?: Record<string, string>;
  body?: string;
}

interface Response {
  statusCode: number,
  body: string,
  headers: Record<string, string>,
  success: boolean,
  error: string,
}

const httpProxyProto = grpc.loadPackageDefinition(packageDefinition).httpproxy;

class GrpcClient {
  private readonly address: string;
  private readonly client: any;

  constructor(host: string, port = 50051) {
    this.address = `${host}:${port}`;
    // @ts-ignore
    this.client = new httpProxyProto.HttpProxy(
      this.address,
      grpc.credentials.createInsecure()
    );

    console.info(`gRPC client connected to ${this.address}`);
  }

  /**
   * Send HTTP request through gRPC
   * @param request - Request parameters
   * @returns Response from gRPC server
   */
  sendRequest(request: Request) {
    return new Promise<Response>((resolve, reject) => {
      // Prepare gRPC request
      const grpcRequest = {
        url: request.url,
        method: request.method || 'GET',
        params: request.params || {},
        headers: request.headers || {},
        body: request.body || ''
      };

      // Call gRPC method
      this.client.SendRequest(grpcRequest, (error: any, response: any) => {
        if (error) {
          console.error('gRPC call failed:', error);
          reject(error);
        } else {
          resolve({
            statusCode: response.status_code,
            body: response.body,
            headers: response.headers,
            success: response.success,
            error: response.error
          });
        }
      });
    });
  }

  close() {
    grpc.closeClient(this.client);
    console.log('gRPC client connection closed');
  }
}

export const grpcClient = new GrpcClient(config.GRPC_SERVER_HOST, config.GRPC_SERVER_PORT);
