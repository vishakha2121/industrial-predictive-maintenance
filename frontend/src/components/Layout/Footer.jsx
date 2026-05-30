import React from 'react'

const Footer = () => {
  const currentYear = new Date().getFullYear()

  return (
    <footer className="bg-white dark:bg-gray-800 border-t border-gray-200 dark:border-gray-700 py-4 px-6 mt-8">
      <div className="flex flex-col md:flex-row justify-between items-center text-sm text-gray-500 dark:text-gray-400">
        <div>
          © {currentYear} Industrial Predictive Maintenance System. All rights reserved.
        </div>
        <div className="flex gap-6 mt-2 md:mt-0">
          <a href="#" className="hover:text-primary-600">Privacy Policy</a>
          <a href="#" className="hover:text-primary-600">Terms of Service</a>
          <a href="#" className="hover:text-primary-600">Contact Support</a>
        </div>
      </div>
    </footer>
  )
}

export default Footer