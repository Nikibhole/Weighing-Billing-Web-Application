import React, { useState } from 'react';
import API from "../api";

function Register() {
  const [form, setForm] = useState({ username: "", email: "", password: "" });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await API.post("/register/", form);
      alert("User Registered Successfully");
    } catch (error) {
      alert("Error in Registration");
    }
  };

  return (
    <div className="container mt-6 col-md-4">
      <h3>Register</h3>
      <form onSubmit={handleSubmit}>
        <input
          type="text"
          className="form-control mb-2"
          name="username"
          placeholder="Enter Username"
          value={form.username}
          onChange={handleChange}
        />
        <input
          type="email"
          className="form-control mb-2"
          name="email"
          placeholder="Enter Email"
          value={form.email}
          onChange={handleChange}
        />
        <input
          type="password"
          className="form-control mb-2"
          name="password"
          placeholder="Enter Password"
          value={form.password}
          onChange={handleChange}
        />
        <button className="btn btn-primary w-50" type="submit">
          Register
        </button>
      </form>
    </div>
  );
}

export default Register;
