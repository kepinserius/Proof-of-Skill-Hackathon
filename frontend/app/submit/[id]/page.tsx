'use client';

import { useState } from 'react';
import { useParams, useRouter } from 'next/navigation';

export default function SubmitPage() {
  const params = useParams();
  const router = useRouter();
  const problemId = params?.id;
  
  const [submissionType, setSubmissionType] = useState<'file' | 'github'>('file');
  const [file, setFile] = useState<File | null>(null);
  const [githubUrl, setGithubUrl] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  
  // Mock data - in a real app this would come from an API
  const problem = {
    id: problemId,
    title: `Problem ${problemId}`,
    description: 'Detailed problem description would be here in a real application.'
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    
    // In a real app, this would upload the file or URL to the backend
    // and redirect to the results page
    setTimeout(() => {
      setIsSubmitting(false);
      // Redirect to results page (mock submission ID)
      router.push('/result/12345');
    }, 1500);
  };

  return (
    <div className="px-4 py-6 sm:px-0">
      <div className="mb-6">
        <button 
          onClick={() => router.back()} 
          className="text-indigo-600 hover:text-indigo-900"
        >
          &larr; Back
        </button>
      </div>
      
      <div className="bg-white shadow sm:rounded-lg">
        <div className="px-4 py-5 sm:p-6">
          <h3 className="text-lg leading-6 font-medium text-gray-900">Submit Solution for {problem.title}</h3>
          <div className="mt-2 max-w-xl text-sm text-gray-500">
            <p>{problem.description}</p>
          </div>
          
          <form onSubmit={handleSubmit} className="mt-5 sm:flex sm:items-center">
            <div className="w-full">
              <div className="flex space-x-4 mb-4">
                <button
                  type="button"
                  onClick={() => setSubmissionType('file')}
                  className={`px-4 py-2 rounded-md ${
                    submissionType === 'file'
                      ? 'bg-indigo-600 text-white'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  }`}
                >
                  Upload File
                </button>
                <button
                  type="button"
                  onClick={() => setSubmissionType('github')}
                  className={`px-4 py-2 rounded-md ${
                    submissionType === 'github'
                      ? 'bg-indigo-600 text-white'
                      : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
                  }`}
                >
                  GitHub Link
                </button>
              </div>
              
              {submissionType === 'file' ? (
                <div className="flex items-center">
                  <label className="block">
                    <span className="sr-only">Choose file</span>
                    <input 
                      type="file" 
                      className="block w-full text-sm text-gray-500
                        file:mr-4 file:py-2 file:px-4
                        file:rounded-md file:border-0
                        file:text-sm file:font-semibold
                        file:bg-indigo-50 file:text-indigo-700
                        hover:file:bg-indigo-100"
                      onChange={(e) => setFile(e.target.files?.[0] || null)}
                      accept=".zip,.tar.gz,.js,.ts,.sol"
                    />
                  </label>
                </div>
              ) : (
                <div>
                  <label htmlFor="github-url" className="block text-sm font-medium text-gray-700">
                    GitHub Repository URL
                  </label>
                  <div className="mt-1">
                    <input
                      type="url"
                      name="github-url"
                      id="github-url"
                      className="shadow-sm focus:ring-indigo-500 focus:border-indigo-500 block w-full sm:text-sm border-gray-300 rounded-md"
                      placeholder="https://github.com/username/repository"
                      value={githubUrl}
                      onChange={(e) => setGithubUrl(e.target.value)}
                      required
                    />
                  </div>
                </div>
              )}
              
              <div className="mt-5">
                <button
                  type="submit"
                  disabled={isSubmitting}
                  className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
                >
                  {isSubmitting ? 'Submitting...' : 'Submit Solution'}
                </button>
              </div>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}