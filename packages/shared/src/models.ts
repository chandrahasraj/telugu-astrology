export interface BirthForm {
  first_name: string;
  last_name: string;
  dob: string;
  tob: string;
  place: string;
  timezone_override: string;
}

export interface BirthResponse {
  input_normalized: Record<string, unknown>;
  profile: Record<string, unknown>;
  raw: Record<string, unknown>;
  derived: Record<string, unknown>;
  debug?: Record<string, unknown>;
}

export interface ApiErrorResponse {
  detail?: string;
}

export class ValidationError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "ValidationError";
  }
}

export class ApiError extends Error {
  status: number;

  constructor(message: string, status: number) {
    super(message);
    this.name = "ApiError";
    this.status = status;
  }
}
