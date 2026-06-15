import React, { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

export const Signup = () => {
	const navigate = useNavigate();
	const [email, setEmail] = useState("");
	const [password, setPassword] = useState("");
	const [message, setMessage] = useState("");

	const backendUrl = import.meta.env.VITE_BACKEND_URL || window.location.origin;

	const handleSubmit = async (event) => {
		event.preventDefault();
		setMessage("");

		try {
			const response = await fetch(`${backendUrl}/api/signup`, {
				method: "POST",
				headers: { "Content-Type": "application/json" },
				body: JSON.stringify({ email, password }),
			});

			const data = await response.json();

			if (!response.ok) {
				setMessage(data.message || "Error al registrar usuario");
				return;
			}

			setMessage("Usuario creado correctamente");
			setTimeout(() => navigate("/login"), 1000);
		} catch (error) {
			setMessage("Error de conexión con el servidor");
		}
	};

	return (
		<div className="container mt-5">
			<div className="row justify-content-center">
				<div className="col-md-5">
					<div className="card shadow">
						<div className="card-body">
							<h2 className="text-center mb-4">Registro</h2>

							{message && <div className="alert alert-info">{message}</div>}

							<form onSubmit={handleSubmit}>
								<div className="mb-3">
									<label className="form-label">Correo electrónico</label>
									<input
										type="email"
										className="form-control"
										value={email}
										onChange={(e) => setEmail(e.target.value)}
										required
									/>
								</div>

								<div className="mb-3">
									<label className="form-label">Contraseña</label>
									<input
										type="password"
										className="form-control"
										value={password}
										onChange={(e) => setPassword(e.target.value)}
										required
									/>
								</div>

								<button className="btn btn-primary w-100">
									Registrarme
								</button>
							</form>

							<p className="text-center mt-3">
								¿Ya tienes cuenta? <Link to="/login">Inicia sesión</Link>
							</p>
						</div>
					</div>
				</div>
			</div>
		</div>
	);
};
