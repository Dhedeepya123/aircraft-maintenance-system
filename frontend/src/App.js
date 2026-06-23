import React from "react";
import Login from "./Login";
import TicketForm from "./TicketForm";
import TicketList from "./TicketList";

function App() {
  return (
    <div style={{ padding: "20px" }}>
      <h1>Aircraft Maintenance System</h1>
      <Login />
      <hr />
      <TicketForm />
      <hr />
      <TicketList />
    </div>
  );
}

export default App;
