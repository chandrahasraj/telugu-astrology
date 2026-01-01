import BirthFormView from "./components/BirthForm";

export default function Home() {
  return (
    <main style={{ maxWidth: 640, margin: "0 auto", padding: "2rem" }}>
      <h1>Telugu Astrology MVP</h1>
      <BirthFormView />
    </main>
  );
}
