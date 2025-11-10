import log from 'loglevel';
import { sendApiRequest } from '@/utils/requests';

interface ExampleResult {
  id: number;
  name: string;
  base_experience: number;
  height: number;
  is_default: boolean;
  order: number;
}

export const example = async () => {
  log.info('Sending example request...');
  const res = await sendApiRequest<ExampleResult>('pokemon/ditto');
  if (!res.ok) {
    return;
  }
  log.info(`Found ${res.data.name}`);
};
