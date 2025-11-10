import { grpcClient } from '@/utils/grpc';

type Method = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';

type QueryParams = Record<string, string | number>;

export async function sendApiRequest<T, K = unknown>(
  path: string,
  opts?: {
    method?: Method;
    data?: K;
    query?: QueryParams;
  }
) {
  const response = await grpcClient.sendRequest({
    url: `https://pokeapi.co/api/v2/${path}`,
    method: opts?.method ?? 'GET',
    headers: {
      'cookie': 'exampleCookie=exampleValue;',
    },
    params: opts?.query,
    body: JSON.stringify(opts?.data) || '',
  });

  return { data: JSON.parse(response.body), ok: response.success } as RequestResult<T>;
}
