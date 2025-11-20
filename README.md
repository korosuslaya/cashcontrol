# React Native Mobile Application

A cross-platform mobile application built with React Native and Expo.

## Project Structure

```
.
├── frontend/           # React Native mobile application
└── README.md           # This file
```

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- iOS Simulator (for iOS development on macOS)
- Android Studio and Android Emulator (for Android development)
- Expo Go app (for testing on physical devices)

### Quick Start

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API base URL
   ```

4. Start the development server:
   ```bash
   npm start
   ```

## Frontend

The frontend is a React Native application scaffolded with Expo and TypeScript. See [frontend/README.md](frontend/README.md) for detailed documentation.

### Key Features

- ✅ TypeScript for type safety
- ✅ React Navigation with tab and stack navigators
- ✅ React Query for server state management
- ✅ Axios API client with JWT authentication
- ✅ Secure token storage with expo-secure-store
- ✅ ESLint and Prettier for code quality
- ✅ Bottom tab navigation with 5 tabs (Home, History, Statistics, Plans, Profile)
- ✅ Authentication flow with login screen
- ✅ Environment variable configuration

### Available Scripts

From the `frontend/` directory:

- `npm start` - Start the Expo development server
- `npm run android` - Run on Android
- `npm run ios` - Run on iOS
- `npm run web` - Run on web
- `npm run lint` - Lint code
- `npm run format` - Format code
- `npm run type-check` - Run TypeScript type checking

## Development

### Code Quality

The project includes ESLint and Prettier configurations to maintain code quality:

```bash
cd frontend
npm run lint        # Check for linting errors
npm run format      # Auto-format code
npm run type-check  # Check TypeScript types
```

### Project Architecture

- **API Client**: Axios-based client with automatic JWT injection and 401 handling
- **State Management**: React Query for server state, Context API for auth state
- **Navigation**: React Navigation with nested navigators (stack + tabs)
- **Security**: JWT tokens stored securely using expo-secure-store
- **Theming**: Centralized theme configuration in `src/theme/`

## License

This project is private and proprietary.
