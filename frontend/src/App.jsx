import React from 'react';
import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';

function Home() {
  return <h1>Welcome to ProPortfolio! (React + Django Magic)</h1>;
}

function App() {
  return (
    <Router>
      <nav>
        <Link to='/'>Home</Link> | <Link to='/inventory'>Inventory</Link> | <Link to='/todo'>Todo</Link>
      </nav>
      <Routes>
        <Route path ='/' element={<Home />} />
      </Routes>
    </Router>
  );
}

export default App;