import React, { useEffect, useState } from "react";

function TicketList() {
  const [tickets, setTickets] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchTickets = async () => {
      try {
        const res = await fetch("http://localhost:8000/tickets");
        if (!res.ok) {
          throw new Error("Failed to fetch tickets");
        }
        const data = await res.json();
        setTickets(data);
      } catch (err) {
        setError(err.message);
      }
    };

    fetchTickets();
  }, []);

  if (error) {
    return <p style={{ color: "red" }}>Error: {error}</p>;
  }

  return (
    <ul>
      {tickets.map((ticket) => (
        <li key={ticket.id}>
          {ticket.title} - {ticket.status}
        </li>
      ))}
    </ul>
  );
}

export default TicketList;
