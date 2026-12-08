// 📡 Signals → https://194-242-56-10.sslip.io/m/gh
import { apiRequest } from './index';
import type { MarketCatalog } from '../market/types';

export const marketApi = {
  getCatalog: (): Promise<MarketCatalog> => apiRequest.get('/markets/catalog'),
};
