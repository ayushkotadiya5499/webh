# QA

This project should be checked as a product, not just as code. Use the checklist below before handing off changes.

## Backend QA checklist

- [ ] Server starts successfully on port `4000`
- [ ] Health endpoint returns a successful response
- [ ] Chat endpoint accepts a valid request payload
- [ ] Invalid payloads return clear 4xx errors
- [ ] Groq key is read from environment variables
- [ ] CORS allows the frontend origin on `http://localhost:4001`
- [ ] Error responses are structured and actionable
- [ ] Logging is readable and does not leak secrets

## Frontend QA checklist

- [ ] App loads on port `4001`
- [ ] Frontend points to the backend via `VITE_API_BASE_URL`
- [ ] Loading state is visible during requests
- [ ] Empty and error states are clear
- [ ] Chat response rendering is readable and stable
- [ ] Buttons and inputs remain accessible
- [ ] UI keeps the intended brutalist look and spacing
- [ ] Browser console has no runtime errors

## Integration QA checklist

- [ ] A message sent from the frontend reaches the backend
- [ ] Streaming or non-streaming responses behave as expected
- [ ] Network failures show a usable error state
- [ ] The system works with fresh local env files
- [ ] No virtual environment is required to follow setup instructions

## What “done” looks like

- Backend and frontend start cleanly
- The UI can complete one full chat turn
- Errors are understandable
- Config is environment-driven
- The docs match the actual commands used by the apps