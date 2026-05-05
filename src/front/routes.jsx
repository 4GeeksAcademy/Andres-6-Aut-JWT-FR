import React from "react";
import { createBrowserRouter } from "react-router-dom";

import Layout from "./pages/Layout.jsx";
import { Home } from "./pages/Home.jsx";
import { Signup } from "./pages/signup.jsx";
import { Login } from "./pages/login.jsx";
import { Private } from "./pages/private.jsx";

export const router = createBrowserRouter([
  {
    path: "/",
    element: <Layout />,
    children: [
      {
        path: "/",
        element: <Home />,
      },
      {
        path: "/signup",
        element: <Signup />,
      },
      {
        path: "/login",
        element: <Login />,
      },
      {
        path: "/private",
        element: <Private />,
      },
      {
        path: "*",
        element: <h1 className="text-center mt-5">Not found!</h1>,
      },
    ],
  },
]);