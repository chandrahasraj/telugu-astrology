import { BirthForm, ValidationError } from "./models";

const DATE_REGEX = /^\d{4}-\d{2}-\d{2}$/;
const TIME_REGEX = /^\d{2}:\d{2}$/;

export function validateBirthForm(form: BirthForm): void {
  if (!form.first_name.trim()) {
    throw new ValidationError("First name is required");
  }
  if (!form.last_name.trim()) {
    throw new ValidationError("Last name is required");
  }
  if (!DATE_REGEX.test(form.dob)) {
    throw new ValidationError("Date of birth must be YYYY-MM-DD");
  }
  if (!TIME_REGEX.test(form.tob)) {
    throw new ValidationError("Time of birth must be HH:MM");
  }
  if (!form.place.trim()) {
    throw new ValidationError("Place of birth is required");
  }
}
