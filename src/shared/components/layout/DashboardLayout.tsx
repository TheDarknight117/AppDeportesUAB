import type { ReactNode } from 'react';
import { Sidebar } from './Sidebar';
import { Navbar } from './Navbar';
import { PwaInstallPrompt } from '../ui/PwaInstallPrompt';

export const DashboardLayout = ({ children }: { children: ReactNode }) => {
  return (
    <div className="min-h-screen bg-bg-light dark:bg-bg-dark text-text-light dark:text-text-dark font-sans transition-colors duration-300">
      <Sidebar />
      <Navbar />
      <main className="md:ml-64 p-6 lg:p-10">
        {children}
      </main>
      <PwaInstallPrompt />
    </div>
  );
};
