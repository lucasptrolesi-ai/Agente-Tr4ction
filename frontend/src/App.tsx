import { Route, Routes } from "react-router-dom";
import { AccessPage } from "./pages/AccessPage";

function App() {
  return (
    <Routes>
      <Route index element={<AccessPage />} />
    </Routes>
  );
}

export default App;
