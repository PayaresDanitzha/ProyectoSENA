public class app {

}
class Persona{
    private String cedula;
    private boolean vih;
    private String email;

    public Persona(String cedula){
        this.cedula = cedula;
    }
    public String getcedula(){
        return cedula;
    }
    public void setVih(boolean valor){
        this.vih = valor;
    }
    public String getVih(){
        if (this.vih){
        return "Positivo";
        }else{
        return "Negativo";
    }
}
    public void setEmail(String correo){
        this.email = correo;
    }
    public String getEmail(){
        return "se a enviando un correo a " + email;
    }
}