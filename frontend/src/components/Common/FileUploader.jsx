import React, { useCallback, useState } from 'react'
import { useDropzone } from 'react-dropzone'
import { motion } from 'framer-motion'
import { Upload, File, X, CheckCircle, AlertCircle } from 'lucide-react'
import { uploadAPI } from '../../services/api'
import toast from 'react-hot-toast'

const FileUploader = ({ onUploadComplete, acceptedTypes = '.csv,.json' }) => {
  const [uploading, setUploading] = useState(false)
  const [file, setFile] = useState(null)
  const [progress, setProgress] = useState(0)

  const onDrop = useCallback((acceptedFiles) => {
    const selectedFile = acceptedFiles[0]
    if (selectedFile) {
      setFile(selectedFile)
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: acceptedTypes.split(',').reduce((acc, type) => ({ ...acc, [type]: [] }), {}),
    maxFiles: 1
  })

  const handleUpload = async () => {
    if (!file) {
      toast.error('Please select a file first')
      return
    }

    setUploading(true)
    setProgress(0)

    const formData = new FormData()
    formData.append('file', file)

    try {
      // Simulate upload progress
      const interval = setInterval(() => {
        setProgress(prev => Math.min(prev + 10, 90))
      }, 200)

      const response = await uploadAPI.uploadCSV(formData)
      
      clearInterval(interval)
      setProgress(100)
      
      toast.success('File uploaded successfully!')
      if (onUploadComplete) onUploadComplete(response)
      
      setTimeout(() => {
        setFile(null)
        setProgress(0)
        setUploading(false)
      }, 1500)
      
    } catch (error) {
      console.error('Upload error:', error)
      toast.error('Upload failed. Please try again.')
      setUploading(false)
    }
  }

  const removeFile = () => {
    setFile(null)
    setProgress(0)
  }

  return (
    <div className="bg-white dark:bg-gray-800 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 p-6">
      <div
        {...getRootProps()}
        className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
          isDragActive
            ? 'border-primary-500 bg-primary-50 dark:bg-primary-900/20'
            : 'border-gray-300 dark:border-gray-600 hover:border-primary-400'
        }`}
      >
        <input {...getInputProps()} />
        <Upload className="mx-auto mb-3 text-gray-400" size={40} />
        {isDragActive ? (
          <p className="text-primary-600">Drop the file here...</p>
        ) : (
          <>
            <p className="text-gray-600 dark:text-gray-300">
              Drag & drop a file here, or click to select
            </p>
            <p className="text-xs text-gray-400 mt-1">
              Supported formats: {acceptedTypes}
            </p>
          </>
        )}
      </div>

      {file && (
        <motion.div
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          className="mt-4 p-4 bg-gray-50 dark:bg-gray-700/50 rounded-lg"
        >
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-2">
              <File size={20} className="text-primary-500" />
              <div>
                <p className="font-medium text-sm">{file.name}</p>
                <p className="text-xs text-gray-500">{(file.size / 1024).toFixed(2)} KB</p>
              </div>
            </div>
            {!uploading && (
              <button onClick={removeFile} className="text-gray-400 hover:text-red-500">
                <X size={18} />
              </button>
            )}
          </div>

          {uploading && (
            <div className="mt-2">
              <div className="flex justify-between text-sm mb-1">
                <span>Uploading...</span>
                <span>{progress}%</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <div
                  className="bg-primary-600 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${progress}%` }}
                />
              </div>
            </div>
          )}

          {!uploading && (
            <button
              onClick={handleUpload}
              className="w-full mt-3 bg-primary-600 hover:bg-primary-700 text-white py-2 rounded-lg flex items-center justify-center gap-2"
            >
              <Upload size={16} />
              Upload File
            </button>
          )}

          {progress === 100 && (
            <div className="mt-2 flex items-center gap-2 text-green-600">
              <CheckCircle size={16} />
              <span className="text-sm">Upload complete!</span>
            </div>
          )}
        </motion.div>
      )}
    </div>
  )
}

export default FileUploader