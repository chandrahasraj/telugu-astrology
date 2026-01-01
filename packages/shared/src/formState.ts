export enum FormStatus {
  Idle = "IDLE",
  Loading = "LOADING",
  Success = "SUCCESS",
  Error = "ERROR",
}

export type FormState = {
  status: FormStatus;
  result: string;
  error: string;
};

import { EMPTY_STRING } from "./config";

export const idleFormState: FormState = {
  status: FormStatus.Idle,
  result: EMPTY_STRING,
  error: EMPTY_STRING,
};
