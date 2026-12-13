import React from 'react';
import { useState, useEffect } from 'react';


export default function App() {

const [seasons, setSeasons] = useState([])
const [selectedYear, setSelectedYear] = useState(null)

  useEffect(() => {
    async function getSelectedYear() {
      const response = await fetch('/api/seasons')
      const years = await response.json()
      console.log(years);
    }
    getSelectedYear()
  }, []);

    useEffect(() => {
    async function getSelectedSeason() {
      const response = await fetch(`/api/rankings/${selectedYear}`)
      const rankings = await response.json()
      console.log(rankings)
    }
    getSelectedSeason()
  }, []);

  return (
    <main>
      <h1>MLB Player Value Analyzer</h1>
      <label htmlFor="season">Season</label>
      <select id="season" disabled>
        <option value="">Select a season</option>
        {/* TODO: Render the available years and bind the selection to state. */}
      </select>
      <p role="status">
        {/* TODO: Show loading, request errors, and empty rankings. */}
      </p>

      <table>
        <caption>Most undervalued hitters</caption>
        <thead>
          <tr>
            <th scope="col">Player</th>
            <th scope="col">Season</th>
            <th scope="col">Salary</th>
            <th scope="col">OPS</th>
            <th scope="col">Value score</th>
          </tr>
        </thead>
        <tbody>
          {/* TODO: Render name, year, salary, ops, and value_score in API order.
              Format salary as USD. */}
        </tbody>
      </table>
    </main>
  );
}
