import { BrowserRouter, Routes, Route } from "react-router-dom";
import ProtectedRoute from "./components/auth/ProtectedRoute";

import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import ToyDetails from "./pages/ToyDetails";
import { ROUTES } from "./routes";

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path={ROUTES.HOME} element={<Login />} />
        <Route path={ROUTES.LOGIN} element={<Login />} />
        <Route path={ROUTES.DASHBOARD} element={
          <ProtectedRoute> 
            <Dashboard /> 
          </ProtectedRoute> }/>
        <Route path={ROUTES.TOY_DETAILS} element={
          <ProtectedRoute>
            <ToyDetails />
          </ProtectedRoute>} />
      </Routes>      
    </BrowserRouter>
  );
}

export default App;
