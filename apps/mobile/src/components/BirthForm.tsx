import { useState } from "react";
import { Button, Pressable, Text, TextInput, View } from "react-native";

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

  const handleChange = (key: keyof BirthForm, value: string) => {
    setForm({ ...form, [key]: value });
  };

  const handleSubmit = async () => {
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

  const timezoneOptions = [
    { label: "Auto (from place)", value: "AUTO" },
    { label: "Asia/Kolkata", value: "Asia/Kolkata" },
    { label: "America/New_York", value: "America/New_York" },
    { label: "Europe/London", value: "Europe/London" },
  ];

  return (
    <View style={{ gap: 8 }}>
      <TextInput placeholder="First name" value={form.first_name} onChangeText={(value) => handleChange("first_name", value)} style={{ borderWidth: 1, padding: 8 }} />
      <TextInput placeholder="Last name" value={form.last_name} onChangeText={(value) => handleChange("last_name", value)} style={{ borderWidth: 1, padding: 8 }} />
      <TextInput placeholder="YYYY-MM-DD" value={form.dob} onChangeText={(value) => handleChange("dob", value)} style={{ borderWidth: 1, padding: 8 }} />
      <TextInput placeholder="HH:MM" value={form.tob} onChangeText={(value) => handleChange("tob", value)} style={{ borderWidth: 1, padding: 8 }} />
      <TextInput placeholder="Place of birth" value={form.place} onChangeText={(value) => handleChange("place", value)} style={{ borderWidth: 1, padding: 8 }} />
      <Text style={{ fontSize: 12, color: "#555" }}>Timezone</Text>
      <View style={{ flexDirection: "row", flexWrap: "wrap", gap: 8 }}>
        {timezoneOptions.map((option) => (
          <Pressable
            key={option.value}
            onPress={() => handleChange("timezone_override", option.value)}
            style={{
              paddingVertical: 6,
              paddingHorizontal: 10,
              borderWidth: 1,
              borderColor: form.timezone_override === option.value ? "#4f46e5" : "#999",
              borderRadius: 6,
              backgroundColor: form.timezone_override === option.value ? "#eef2ff" : "#fff",
            }}
          >
            <Text>{option.label}</Text>
          </Pressable>
        ))}
      </View>
      <Button title={state.status === FormStatus.Loading ? "Computing..." : "Compute"} onPress={handleSubmit} disabled={state.status === FormStatus.Loading} />
      {state.error ? <Text style={{ color: "red" }}>{state.error}</Text> : null}
      {state.result ? <Text selectable style={{ fontFamily: "Courier", marginTop: 12 }}>{state.result}</Text> : null}
    </View>
  );
}
