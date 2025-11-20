# Frontend - React Native Mobile App

This is a React Native mobile application built with Expo and TypeScript.

## Features

- **React Native + Expo**: Cross-platform mobile development
- **TypeScript**: Type-safe development
- **React Navigation**: Tab and stack navigation
- **React Query**: Server state management
- **Axios**: API client with JWT authentication
- **Secure Storage**: JWT token storage using expo-secure-store
- **ESLint + Prettier**: Code quality and formatting

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn
- Expo CLI (installed automatically)

### Installation

```bash
cd frontend
npm install
```

### Environment Variables

Create a `.env` file in the frontend directory:

```env
EXPO_PUBLIC_API_BASE_URL=http://localhost:8000
```

### Running the App

```bash
npm start
```

This will open the Expo developer tools. You can then:
- Press `i` to open iOS simulator
- Press `a` to open Android emulator
- Scan QR code with Expo Go app on your phone

### Available Scripts

- `npm start` - Start the Expo development server
- `npm run android` - Start on Android
- `npm run ios` - Start on iOS
- `npm run web` - Start on web
- `npm run lint` - Run ESLint
- `npm run format` - Format code with Prettier
- `npm run type-check` - Run TypeScript type checking

## Project Structure

```
src/
├── api/              # API client and endpoints
│   ├── client.ts     # Axios client with JWT injection
│   └── auth.ts       # Authentication API
├── components/       # Reusable components
├── context/          # React contexts
│   └── AuthContext.tsx
├── hooks/            # Custom hooks
├── navigation/       # Navigation configuration
│   ├── RootNavigator.tsx
│   └── MainTabNavigator.tsx
├── screens/          # Screen components
│   ├── AuthScreen.tsx
│   ├── HomeScreen.tsx
│   ├── HistoryScreen.tsx
│   ├── StatisticsScreen.tsx
│   ├── PlansScreen.tsx
│   └── ProfileScreen.tsx
├── theme/            # Theme configuration
│   └── colors.ts
└── types/            # TypeScript types
    ├── auth.ts
    └── navigation.ts
```

## Authentication

The app includes a placeholder authentication flow:

1. **Email/Password**: Enter credentials to hit `/api/token/` endpoint
2. **Manual Token**: Paste a JWT token directly for testing

Once authenticated, the JWT is stored securely and automatically injected into all API requests.

## Navigation

The app includes a bottom tab navigator with 5 tabs:

- **Home**: Main dashboard
- **History**: Activity history
- **Statistics**: Analytics and charts
- **Plans**: Planning and scheduling
- **Profile**: User profile and settings

## API Client

The API client automatically:
- Injects JWT from secure storage into request headers
- Handles 401 responses by clearing the token
- Reads base URL from environment variables

## Development

### Type Checking

```bash
npm run type-check
```

### Linting

```bash
npm run lint
```

### Formatting

```bash
npm run format
```
