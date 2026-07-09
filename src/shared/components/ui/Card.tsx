import type { HTMLAttributes } from 'react';
import { cn } from '../../utils/cn';

interface CardProps extends HTMLAttributes<HTMLDivElement> {}

export const Card = ({ className, children, ...props }: CardProps) => {
  return (
    <div className={cn("bg-white dark:bg-bg-dark-card rounded-2xl shadow-sm border border-slate-100 dark:border-slate-800/80 p-6 transition-all hover:shadow-md", className)} {...props}>
      {children}
    </div>
  );
};
