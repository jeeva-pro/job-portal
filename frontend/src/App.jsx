import { useState } from 'react'
import RegisterPage from './pages/RegisterPage'
import LoginPage from './pages/LoginPage'
import JobListPage from './pages/JobListPage'
import ApplyJobPage from './pages/ApplyJobPage'
import { BrowserRouter, Routes, Route } from 'react-router-dom'


function App() {
  

  return (
    <BrowserRouter>
      <Routes>
        
        <Route path="/register" element={<RegisterPage />} />
        <Route path="/" element={<LoginPage />} />
        <Route path="/jobs" element={<JobListPage />} />
        <Route path="/apply/:jobId" element={<ApplyJobPage />} />
        
      </Routes>
    </BrowserRouter>
  )
}

export default App
