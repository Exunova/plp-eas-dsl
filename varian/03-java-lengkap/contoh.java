@interface Penanda { }
interface BisaDicetak {
    void cetak();
}
enum StatusPesanan { BARU, DALAM_PROSES, selesai }
record Alamat(String kota, String KodePos) { }
class Pesanan<T> {
    static final int MAKS_ITEM = 10, batasItem = 20;
    private int jumlah_item;
    private String namaPembeli;
    public Pesanan(String NamaPembeli) { }
    void tambahItem(int jumlahItem, int JumlahBaru) {
        int total_item = 0, totalItem = 0;
    }
    void Cetak() { }
}
