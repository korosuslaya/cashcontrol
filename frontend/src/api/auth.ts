import { apiClient } from './client';
import { AuthTokens, LoginCredentials } from '../types';

export const authApi = {
  login: async (credentials: LoginCredentials): Promise<AuthTokens> => {
    return apiClient.post<AuthTokens>('/api/token/', credentials);
  },

  refreshToken: async (refresh: string): Promise<AuthTokens> => {
    return apiClient.post<AuthTokens>('/api/token/refresh/', { refresh });
  },
};
