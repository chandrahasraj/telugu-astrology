"use client";

import { useState } from "react";

import {
  BirthForm,
  EMPTY_STRING,
  FormStatus,
  ValidationError,
  computeBirth,
  formatJson,
  getApiBaseUrl,
  idleFormState,
  validateBirthForm,
} from "../../../../packages/shared/src";

const defaultForm: BirthForm = {
  first_name: "",
  last_name: "",
  dob: "",
  tob: "",
  place: "",
  timezone_override: "AUTO",
};
const API_URL = getApiBaseUrl();

export default function BirthFormView() {
  const [form, setForm] = useState<BirthForm>(defaultForm);
  const [state, setState] = useState(idleFormState);

  const handleChange = (event: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [event.target.name]: event.target.value });
  };

  const handleSubmit = async (event: React.FormEvent) => {
    event.preventDefault();
    setState({ status: FormStatus.Loading, result: EMPTY_STRING, error: EMPTY_STRING });

    try {
      validateBirthForm(form);
      const data = await computeBirth(API_URL, form);
      setState({ status: FormStatus.Success, result: formatJson(data), error: EMPTY_STRING });
    } catch (err) {
      if (err instanceof ValidationError) {
        setState({ status: FormStatus.Error, result: EMPTY_STRING, error: err.message });
        return;
      }
      if (err instanceof Error) {
        setState({ status: FormStatus.Error, result: EMPTY_STRING, error: err.message });
        return;
      }
      setState({ status: FormStatus.Error, result: EMPTY_STRING, error: "Unknown error" });
    }
  };

  return (
    <div>
      <form onSubmit={handleSubmit} style={{ display: "grid", gap: "1rem" }}>
        <input name="first_name" placeholder="First name" value={form.first_name} onChange={handleChange} required />
        <input name="last_name" placeholder="Last name" value={form.last_name} onChange={handleChange} required />
        <input name="dob" placeholder="YYYY-MM-DD" value={form.dob} onChange={handleChange} required />
        <input name="tob" placeholder="HH:MM" value={form.tob} onChange={handleChange} required />
        <input name="place" placeholder="Place of birth" value={form.place} onChange={handleChange} required />
        <label style={{ display: "grid", gap: "0.25rem" }}>
          Timezone
          <select
            name="timezone_override"
            value={form.timezone_override}
            onChange={(event) => setForm({ ...form, timezone_override: event.target.value })}
          >
            <option value="AUTO">Auto (from place)</option>
            <option value="Asia/Kolkata">Asia/Kolkata</option>
            <option value="America/New_York">America/New_York</option>
            <option value="Europe/London">Europe/London</option>
          </select>
        </label>
        <button type="submit" disabled={state.status === FormStatus.Loading}>
          {state.status === FormStatus.Loading ? "Computing..." : "Compute"}
        </button>
      </form>
      {state.error && <p style={{ color: "red" }}>{state.error}</p>}
      {state.result && (
        <pre style={{ marginTop: "1.5rem", background: "#f7f7f7", padding: "1rem" }}>{state.result}</pre>
      )}
    </div>
  );
}
