//
// travel_project/frontend/auth.js
//
document.addEventListener('DOMContentLoaded', () => {
    const googleSignInBtn = document.getElementById('google-signin-btn');
  
    // Google Sign-In
    googleSignInBtn.addEventListener('click', () => {
      const provider = new firebase.auth.GoogleAuthProvider();
      auth.signInWithPopup(provider)
        .then((result) => {
          // This gives you a Google Access Token. You can use it to access the Google API.
          const credential = result.credential;
          const token = credential.accessToken;
          // The signed-in user info.
          const user = result.user;
          
          console.log('User signed in:', user.displayName);
          alert(`Welcome, ${user.displayName}`);
          // You can now update the UI to show the user is logged in
          googleSignInBtn.textContent = `Hello, ${user.displayName}`;
  
        }).catch((error) => {
          // Handle Errors here.
          const errorCode = error.code;
          const errorMessage = error.message;
          console.error('Sign-in error', errorMessage);
          alert(`Error: ${errorMessage}`);
        });
    });
  });