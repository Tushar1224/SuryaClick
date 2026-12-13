"use client";

import { useEffect, useState } from "react";
import styles from "./page.module.css";

export default function Home() {
  const [apiStatus, setApiStatus] = useState("Checking...");

  useEffect(() => {
    const apiBaseUrl =
      process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000";
    const controller = new AbortController();

    fetch(`${apiBaseUrl}/health`, { signal: controller.signal })
      .then((response) => {
        setApiStatus(response.ok ? "Available" : `HTTP ${response.status}`);
      })
      .catch((error: unknown) => {
        if (error instanceof DOMException && error.name === "AbortError") {
          return;
        }

        setApiStatus("Unavailable");
      });

    return () => controller.abort();
  }, []);

  return (
    <div className={styles.page}>
      <main className={styles.main}>
        <p className={styles.eyebrow}>SuryaClick</p>
        <h1>Frontend is ready</h1>
        <p className={styles.description}>
          Next.js frontend connected to the SuryaClick API.
        </p>
        <p className={styles.status}>
          API health: <strong>{apiStatus}</strong>
        </p>
      </main>
    </div>
  );
}
