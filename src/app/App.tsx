import { AppProvider } from './providers';
import { AppRouter } from './routes';

export const App = () => {
  return (
    <AppProvider>
      <AppRouter />
    </AppProvider>
  );
};
