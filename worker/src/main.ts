import log from 'loglevel';
import { example } from '@/services/example';
import { NODE_ENV } from '@/config';

log.setLevel(NODE_ENV === 'development' ? log.levels.INFO : log.levels.WARN);

example().then(() => log.info('Done'));
