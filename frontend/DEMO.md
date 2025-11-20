# Demo Guide

This guide will help you test the authentication flow and navigation in the app.

## Prerequisites

1. Start the Expo development server:
   ```bash
   npm start
   ```

2. Open the app in:
   - **iOS Simulator**: Press `i`
   - **Android Emulator**: Press `a`
   - **Web Browser**: Press `w`
   - **Physical Device**: Scan the QR code with Expo Go app

## Testing Authentication

The app includes two authentication methods:

### Method 1: Email/Password (when backend is ready)

1. Launch the app - you'll see the authentication screen
2. Select "Email/Password" tab
3. Enter credentials:
   - Email: `test@example.com`
   - Password: `password123`
4. Tap "Sign In"
5. If backend is running and credentials are valid, you'll be authenticated

### Method 2: Manual Token Entry (for testing)

1. Launch the app - you'll see the authentication screen
2. Select "Token" tab
3. Paste a valid JWT token (you can get this from your backend API)
4. Tap "Sign In with Token"
5. The token will be stored securely and you'll be authenticated

## Testing Navigation

Once authenticated, you'll see the bottom tab navigation with 5 tabs:

1. **Home** (🏠) - Main dashboard (placeholder)
2. **History** (🕐) - Activity history (placeholder)
3. **Statistics** (📊) - Analytics and charts (placeholder)
4. **Plans** (📅) - Planning and scheduling (placeholder)
5. **Profile** (👤) - User profile and logout

### Testing Logout

1. Navigate to the Profile tab
2. Tap the "Logout" button
3. Confirm the logout action
4. You'll be returned to the authentication screen
5. The JWT token will be removed from secure storage

## Testing API Client

The API client is pre-configured to:

1. Read the base URL from environment variables (`.env` file)
2. Automatically inject JWT token into request headers
3. Handle 401 responses by clearing the token and returning to login

To test API calls:

1. Update `.env` with your backend URL:
   ```env
   EXPO_PUBLIC_API_BASE_URL=http://localhost:8000
   ```

2. The API client is available at `src/api/client.ts`
3. Add your endpoints in `src/api/` directory
4. Use React Query hooks in your components

## Environment Variables

The app reads environment variables with the `EXPO_PUBLIC_` prefix:

- `EXPO_PUBLIC_API_BASE_URL` - Backend API base URL (default: `http://localhost:8000`)

To change the API URL:

1. Edit `.env` file in the frontend directory
2. Restart the Expo development server

## Troubleshooting

### App not starting

```bash
# Clear cache and restart
npx expo start -c
```

### TypeScript errors

```bash
npm run type-check
```

### Linting errors

```bash
npm run lint
```

### Cannot connect to backend

- Make sure your backend is running
- Check the `EXPO_PUBLIC_API_BASE_URL` in `.env`
- If testing on a physical device, use your computer's IP address instead of `localhost`
- Example: `EXPO_PUBLIC_API_BASE_URL=http://192.168.1.100:8000`

## Next Steps

1. Implement actual screen content for each tab
2. Add more API endpoints in `src/api/`
3. Create reusable components in `src/components/`
4. Add custom hooks in `src/hooks/`
5. Implement data fetching with React Query
6. Add charts using victory-native
7. Implement user profile management
