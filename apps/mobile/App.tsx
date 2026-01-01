import { SafeAreaView, ScrollView, Text } from "react-native";

import BirthFormView from "./src/components/BirthForm";

export default function App() {
  return (
    <SafeAreaView style={{ flex: 1 }}>
      <ScrollView contentContainerStyle={{ padding: 16, gap: 12 }}>
        <Text style={{ fontSize: 24, fontWeight: "600" }}>Telugu Astrology MVP</Text>
        <BirthFormView />
      </ScrollView>
    </SafeAreaView>
  );
}
