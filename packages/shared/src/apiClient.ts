import { ApiError, ApiErrorResponse, BirthForm, BirthResponse } from "./models";

type OptionsPayload = Record<string, unknown>;

export async function computeBirth(baseUrl: string, payload: BirthForm): Promise<BirthResponse> {
  const { timezone_override, ...base } = payload;
  const options: OptionsPayload = { debug: true };
  if (timezone_override && timezone_override !== "AUTO") {
    options.timezone_override = timezone_override;
  }

  const response = await fetch(`${baseUrl}/v1/compute/birth`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      ...base,
      options,
    }),
  });

  if (!response.ok) {
    let message = "Request failed";
    try {
      const data = (await response.json()) as ApiErrorResponse;
      if (data.detail) {
        message = data.detail;
      }
    } catch {
      const text = await response.text();
      if (text) {
        message = text;
      }
    }
    throw new ApiError(message, response.status);
  }

  return (await response.json()) as BirthResponse;
}
