import dotenv from 'dotenv';

dotenv.config();

export const NODE_ENV = process.env.NODE_ENV || 'development';

export const GRPC_SERVER_HOST = process.env.GRPC_SERVER_HOST || '';
export const GRPC_SERVER_PORT = Number(process.env.GRPC_SERVER_PORT || 50051);
