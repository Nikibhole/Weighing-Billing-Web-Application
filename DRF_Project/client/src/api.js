import axios from 'axios'

const API = axios.create({
baseURL:"http://localhost:8000/api",
});


//add jwt token in every request

API.interceptors.request.use((req)=>{
   const token = localstorage.getitem("token")
   if(token)
   {
     req.headers.Authoriztion = 'Bearer $(token)'
   }
   return req
   })

   export default API
