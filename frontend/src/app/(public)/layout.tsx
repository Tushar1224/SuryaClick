import type { ReactNode } from "react";
import { AppShell } from "@/components/app-shell";

export default function PublicLayout({ children }: { children: ReactNode }) {
  return <AppShell area="public">{children}</AppShell>;
}
