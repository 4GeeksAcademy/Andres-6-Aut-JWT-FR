import React from "react";
import { Link } from "react-router-dom";

export const Home = () => {
    return (
        <div className="container mt-5">
            <div className="row justify-content-center">
                <div className="col-12 col-md-8 text-center">
                    <h1 className="mb-4">Autenticación JWT con Flask y React</h1>

                    <p className="lead">
                        Proyecto funcional con registro, inicio de sesión,
                        ruta privada, validación de token y cierre de sesión.
                    </p>

                    <div className="mt-4">
                        <Link to="/signup" className="btn btn-primary me-2">
                            Crear cuenta
                        </Link>

                        <Link to="/login" className="btn btn-success me-2">
                            Iniciar sesión
                        </Link>

                        <Link to="/private" className="btn btn-dark">
                            Página privada
                        </Link>
                    </div>
                </div>
            </div>
        </div>
    );
};