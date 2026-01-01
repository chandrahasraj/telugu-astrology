const DEFAULT_API_URL = "http://localhost:8000";

type EnvSource = Record<string, string | undefined>;

function resolveEnv(): EnvSource {
  if (typeof process !== "undefined" && process.env) {
    return process.env as EnvSource;
  }
  return {};
}

export function getApiBaseUrl(): string {
  const env = resolveEnv();
  return env.NEXT_PUBLIC_API_URL || env.EXPO_PUBLIC_API_URL || DEFAULT_API_URL;
}

export function formatJson(value: unknown): string {
  return JSON.stringify(value, null, 2);
}

export const EMPTY_STRING = "";
