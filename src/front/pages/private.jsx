import React, { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";

export const Private = () => {
	const navigate = useNavigate();
	const [user, setUser] = useState(null);
	const [message, setMessage] = useState("Validando usuario...");

	const backendUrl = import.meta.env.VITE_BACKEND_URL || window.location.origin;

	useEffect(() => {
		const validateToken = async () => {
			const token = sessionStorage.getItem("token");

			if (!token) {
				navigate("/login");
				return;
			}

			try {
				const response = await fetch(`${backendUrl}/api/private`, {
					method: "GET",
					headers: {
						Authorization: `Bearer ${token}`,
					},
				});

				const data = await response.json();

				if (!response.ok) {
					sessionStorage.removeItem("token");
					navigate("/login");
					return;
				}

				setUser(data.user);
				setMessage(data.message);
			} catch (error) {
				sessionStorage.removeItem("token");
				navigate("/login");
			}
		};

		validateToken();
	}, [backendUrl, navigate]);

	const handleLogout = () => {
		sessionStorage.removeItem("token");
		navigate("/login");
	};

	return (
		<div className="container mt-5">
			<div className="row justify-content-center">
				<div className="col-md-7">
					<div className="card shadow">
						<div className="card-body text-center">
							<h1>Página privada</h1>

							<div className="alert alert-success mt-3">
								{message}
							</div>

							{user && (
								<div className="mt-3">
									<p>
										<strong>ID:</strong> {user.id}
									</p>
									<p>
										<strong>Email:</strong> {user.email}
									</p>
								</div>
							)}

							<button className="btn btn-danger mt-3" onClick={handleLogout}>
								Cerrar sesión
							</button>
						</div>
					</div>
				</div>
			</div>
		</div>
	);
};
