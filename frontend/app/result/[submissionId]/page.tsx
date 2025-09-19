'use client';

import { useState, useEffect } from 'react';
import { useParams } from 'next/navigation';

export default function ResultPage() {
  const params = useParams();
  const submissionId = params?.submissionId;
  
  // Mock data - in a real app this would come from an API
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  
  useEffect(() => {
    // Simulate API call
    setTimeout(() => {
      setResult({
        id: submissionId,
        problemId: '1',
        status: 'completed',
        score: 92,
        breakdown: {
          correctness: 85,
          style: 90,
          originality: 100
        },
        feedback: 'Great solution! Your implementation correctly handles all edge cases.',
        certificateCid: 'QmXoypizjW3WknFiJnKLwHCnL72vedxjQkDDP1mXWo6uco',
        logs: [
          'Unit tests: 10/10 passed',
          'Static analysis: No critical issues found',
          'LLM review: Good code structure and documentation',
          'Plagiarism check: 0% similarity detected'
        ]
      });
      setLoading(false);
    }, 1000);
  }, [submissionId]);

  if (loading) {
    return (
      <div className="px-4 py-6 sm:px-0">
        <div className="bg-white shadow sm:rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <div className="flex justify-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-indigo-600"></div>
            </div>
            <p className="mt-4 text-center text-gray-500">
              Evaluating your submission...
            </p>
          </div>
        </div>
      </div>
    );
  }

  if (!result) {
    return (
      <div className="px-4 py-6 sm:px-0">
        <div className="bg-white shadow sm:rounded-lg">
          <div className="px-4 py-5 sm:p-6">
            <p className="text-center text-gray-500">
              Result not found
            </p>
          </div>
        </div>
      </div>
    );
  }

  return (
    <div className="px-4 py-6 sm:px-0">
      <div className="bg-white shadow sm:rounded-lg">
        <div className="px-4 py-5 sm:p-6">
          <h3 className="text-lg leading-6 font-medium text-gray-900">Submission Result</h3>
          
          <div className="mt-6 grid grid-cols-1 gap-5 sm:grid-cols-3">
            <div className="bg-indigo-50 overflow-hidden shadow rounded-lg">
              <div className="px-4 py-5 sm:p-6">
                <div className="text-sm font-medium text-indigo-600">Final Score</div>
                <div className="mt-1 text-3xl font-semibold text-gray-900">{result.score}/100</div>
              </div>
            </div>
            
            <div className="bg-green-50 overflow-hidden shadow rounded-lg">
              <div className="px-4 py-5 sm:p-6">
                <div className="text-sm font-medium text-green-600">Correctness</div>
                <div className="mt-1 text-3xl font-semibold text-gray-900">{result.breakdown.correctness}</div>
              </div>
            </div>
            
            <div className="bg-blue-50 overflow-hidden shadow rounded-lg">
              <div className="px-4 py-5 sm:p-6">
                <div className="text-sm font-medium text-blue-600">Style</div>
                <div className="mt-1 text-3xl font-semibold text-gray-900">{result.breakdown.style}</div>
              </div>
            </div>
          </div>
          
          <div className="mt-8">
            <h4 className="text-md font-medium text-gray-900">Evaluation Details</h4>
            <div className="mt-4 bg-gray-50 p-4 rounded-md">
              <p className="text-gray-600">{result.feedback}</p>
            </div>
          </div>
          
          <div className="mt-8">
            <h4 className="text-md font-medium text-gray-900">Logs</h4>
            <ul className="mt-2 divide-y divide-gray-200">
              {result.logs.map((log: string, index: number) => (
                <li key={index} className="py-2">
                  <p className="text-sm text-gray-600">{log}</p>
                </li>
              ))}
            </ul>
          </div>
          
          <div className="mt-8 flex justify-between">
            <button
              type="button"
              className="inline-flex items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              View Certificate
            </button>
            <button
              type="button"
              className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
            >
              Submit Another Solution
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}