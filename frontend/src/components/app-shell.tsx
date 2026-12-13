import type { ReactNode } from "react";

type AppShellProps = {
  area: "public" | "admin";
  children: ReactNode;
};

export function AppShell({ area, children }: AppShellProps) {
  return <div data-app-shell={area}>{children}</div>;
}
