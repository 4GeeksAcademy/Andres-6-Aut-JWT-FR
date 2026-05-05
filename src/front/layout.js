import React from "react";
import { BrowserRouter } from "react-router-dom";
import { Navbar } from "../components/Navbar.jsx";
import { AppRoutes } from "./routes.jsx";

const Layout = () => {
  const basename = process.env.BASENAME || "";

  return (
    <BrowserRouter basename={basename}>
      <Navbar />
      <AppRoutes />
    </BrowserRouter>
  );
};

export default Layout;
