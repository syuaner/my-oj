class Widget {
public:
    Widget() {
        ++alive_;
        ++created_;
    }

    Widget(const Widget&) {
        ++alive_;
        ++created_;
    }

    ~Widget() {
        --alive_;
    }

    static int alive() {
        return alive_;
    }

    static int created() {
        return created_;
    }

private:
    inline static int alive_ = 0;
    inline static int created_ = 0;
};
