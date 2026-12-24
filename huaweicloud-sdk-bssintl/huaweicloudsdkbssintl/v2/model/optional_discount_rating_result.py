# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class OptionalDiscountRatingResult:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'discount_id': 'str',
        'amount': 'decimal.Decimal',
        'official_website_amount': 'decimal.Decimal',
        'discount_amount': 'decimal.Decimal',
        'measure_id': 'int',
        'discount_type': 'int',
        'discount_name': 'str',
        'best_offer': 'int',
        'product_rating_results': 'list[PeriodProductRatingResult]',
        'installment_official_website_amount': 'str',
        'installment_official_discount_amount': 'str',
        'installment_amount': 'str',
        'installment_period_type': 'int',
        'segment_installment_amounts': 'list[SegmentInstallmentAmount]'
    }

    attribute_map = {
        'discount_id': 'discount_id',
        'amount': 'amount',
        'official_website_amount': 'official_website_amount',
        'discount_amount': 'discount_amount',
        'measure_id': 'measure_id',
        'discount_type': 'discount_type',
        'discount_name': 'discount_name',
        'best_offer': 'best_offer',
        'product_rating_results': 'product_rating_results',
        'installment_official_website_amount': 'installment_official_website_amount',
        'installment_official_discount_amount': 'installment_official_discount_amount',
        'installment_amount': 'installment_amount',
        'installment_period_type': 'installment_period_type',
        'segment_installment_amounts': 'segment_installment_amounts'
    }

    def __init__(self, discount_id=None, amount=None, official_website_amount=None, discount_amount=None, measure_id=None, discount_type=None, discount_name=None, best_offer=None, product_rating_results=None, installment_official_website_amount=None, installment_official_discount_amount=None, installment_amount=None, installment_period_type=None, segment_installment_amounts=None):
        r"""OptionalDiscountRatingResult

        The model defined in huaweicloud sdk

        :param discount_id: 折扣优惠ID。
        :type discount_id: str
        :param amount: 总额，即最终优惠后的金额。 amount&#x3D; official_website_amount - discount_amount。
        :type amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        :param official_website_amount: 包年/包月产品的官网价。
        :type official_website_amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        :param discount_amount: 可选折扣优惠额，如商务折扣、伙伴折扣、促销折扣和折扣券选用时的优惠额。
        :type discount_amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        :param measure_id: 价格度量单位标识。 1：美元
        :type measure_id: int
        :param discount_type: 折扣优惠类型。商务授权折扣：605(华为云BE场景下的合同商务折扣)、伙伴授予折扣：606(分销商BE场景下的合同商务折扣)、伙伴设置折扣：607(合作伙伴设置折扣-折扣率)
        :type discount_type: int
        :param discount_name: 折扣名称。
        :type discount_name: str
        :param best_offer: 是否为最优折扣。 0：不是最优折扣，为缺省值。1：是最优折扣最优折扣：在商务折扣、伙伴折扣中选择（优惠金额最大的折扣为最优，优惠金额相等则按此顺序排优先级），促销折扣，折扣券不参与最优折扣的计算。
        :type best_offer: int
        :param product_rating_results: 产品询价结果，具体参见PeriodProductRatingResult。
        :type product_rating_results: list[:class:`huaweicloudsdkbssintl.v2.PeriodProductRatingResult`]
        :param installment_official_website_amount: 固定分期价格场景下，分期金额的官网价。
        :type installment_official_website_amount: str
        :param installment_official_discount_amount: 固定分期价格场景下，分期金额的折扣价。
        :type installment_official_discount_amount: str
        :param installment_amount: 固定分期价格场景下，分期金额的成交价。 说明：分期金额的成交价&#x3D;分期金额的官网价-分期金额的折扣价。
        :type installment_amount: str
        :param installment_period_type: 分期付款的周期类型。 2：月
        :type installment_period_type: int
        :param segment_installment_amounts: 不固定分期价格场景下，分期金额信息，具体参见表SegmentInstallmentAmount。
        :type segment_installment_amounts: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentAmount`]
        """
        
        

        self._discount_id = None
        self._amount = None
        self._official_website_amount = None
        self._discount_amount = None
        self._measure_id = None
        self._discount_type = None
        self._discount_name = None
        self._best_offer = None
        self._product_rating_results = None
        self._installment_official_website_amount = None
        self._installment_official_discount_amount = None
        self._installment_amount = None
        self._installment_period_type = None
        self._segment_installment_amounts = None
        self.discriminator = None

        if discount_id is not None:
            self.discount_id = discount_id
        if amount is not None:
            self.amount = amount
        if official_website_amount is not None:
            self.official_website_amount = official_website_amount
        if discount_amount is not None:
            self.discount_amount = discount_amount
        if measure_id is not None:
            self.measure_id = measure_id
        if discount_type is not None:
            self.discount_type = discount_type
        if discount_name is not None:
            self.discount_name = discount_name
        if best_offer is not None:
            self.best_offer = best_offer
        if product_rating_results is not None:
            self.product_rating_results = product_rating_results
        if installment_official_website_amount is not None:
            self.installment_official_website_amount = installment_official_website_amount
        if installment_official_discount_amount is not None:
            self.installment_official_discount_amount = installment_official_discount_amount
        if installment_amount is not None:
            self.installment_amount = installment_amount
        if installment_period_type is not None:
            self.installment_period_type = installment_period_type
        if segment_installment_amounts is not None:
            self.segment_installment_amounts = segment_installment_amounts

    @property
    def discount_id(self):
        r"""Gets the discount_id of this OptionalDiscountRatingResult.

        折扣优惠ID。

        :return: The discount_id of this OptionalDiscountRatingResult.
        :rtype: str
        """
        return self._discount_id

    @discount_id.setter
    def discount_id(self, discount_id):
        r"""Sets the discount_id of this OptionalDiscountRatingResult.

        折扣优惠ID。

        :param discount_id: The discount_id of this OptionalDiscountRatingResult.
        :type discount_id: str
        """
        self._discount_id = discount_id

    @property
    def amount(self):
        r"""Gets the amount of this OptionalDiscountRatingResult.

        总额，即最终优惠后的金额。 amount= official_website_amount - discount_amount。

        :return: The amount of this OptionalDiscountRatingResult.
        :rtype: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        return self._amount

    @amount.setter
    def amount(self, amount):
        r"""Sets the amount of this OptionalDiscountRatingResult.

        总额，即最终优惠后的金额。 amount= official_website_amount - discount_amount。

        :param amount: The amount of this OptionalDiscountRatingResult.
        :type amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        self._amount = amount

    @property
    def official_website_amount(self):
        r"""Gets the official_website_amount of this OptionalDiscountRatingResult.

        包年/包月产品的官网价。

        :return: The official_website_amount of this OptionalDiscountRatingResult.
        :rtype: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        return self._official_website_amount

    @official_website_amount.setter
    def official_website_amount(self, official_website_amount):
        r"""Sets the official_website_amount of this OptionalDiscountRatingResult.

        包年/包月产品的官网价。

        :param official_website_amount: The official_website_amount of this OptionalDiscountRatingResult.
        :type official_website_amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        self._official_website_amount = official_website_amount

    @property
    def discount_amount(self):
        r"""Gets the discount_amount of this OptionalDiscountRatingResult.

        可选折扣优惠额，如商务折扣、伙伴折扣、促销折扣和折扣券选用时的优惠额。

        :return: The discount_amount of this OptionalDiscountRatingResult.
        :rtype: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        return self._discount_amount

    @discount_amount.setter
    def discount_amount(self, discount_amount):
        r"""Sets the discount_amount of this OptionalDiscountRatingResult.

        可选折扣优惠额，如商务折扣、伙伴折扣、促销折扣和折扣券选用时的优惠额。

        :param discount_amount: The discount_amount of this OptionalDiscountRatingResult.
        :type discount_amount: :class:`huaweicloudsdkbssintl.v2.decimal.Decimal`
        """
        self._discount_amount = discount_amount

    @property
    def measure_id(self):
        r"""Gets the measure_id of this OptionalDiscountRatingResult.

        价格度量单位标识。 1：美元

        :return: The measure_id of this OptionalDiscountRatingResult.
        :rtype: int
        """
        return self._measure_id

    @measure_id.setter
    def measure_id(self, measure_id):
        r"""Sets the measure_id of this OptionalDiscountRatingResult.

        价格度量单位标识。 1：美元

        :param measure_id: The measure_id of this OptionalDiscountRatingResult.
        :type measure_id: int
        """
        self._measure_id = measure_id

    @property
    def discount_type(self):
        r"""Gets the discount_type of this OptionalDiscountRatingResult.

        折扣优惠类型。商务授权折扣：605(华为云BE场景下的合同商务折扣)、伙伴授予折扣：606(分销商BE场景下的合同商务折扣)、伙伴设置折扣：607(合作伙伴设置折扣-折扣率)

        :return: The discount_type of this OptionalDiscountRatingResult.
        :rtype: int
        """
        return self._discount_type

    @discount_type.setter
    def discount_type(self, discount_type):
        r"""Sets the discount_type of this OptionalDiscountRatingResult.

        折扣优惠类型。商务授权折扣：605(华为云BE场景下的合同商务折扣)、伙伴授予折扣：606(分销商BE场景下的合同商务折扣)、伙伴设置折扣：607(合作伙伴设置折扣-折扣率)

        :param discount_type: The discount_type of this OptionalDiscountRatingResult.
        :type discount_type: int
        """
        self._discount_type = discount_type

    @property
    def discount_name(self):
        r"""Gets the discount_name of this OptionalDiscountRatingResult.

        折扣名称。

        :return: The discount_name of this OptionalDiscountRatingResult.
        :rtype: str
        """
        return self._discount_name

    @discount_name.setter
    def discount_name(self, discount_name):
        r"""Sets the discount_name of this OptionalDiscountRatingResult.

        折扣名称。

        :param discount_name: The discount_name of this OptionalDiscountRatingResult.
        :type discount_name: str
        """
        self._discount_name = discount_name

    @property
    def best_offer(self):
        r"""Gets the best_offer of this OptionalDiscountRatingResult.

        是否为最优折扣。 0：不是最优折扣，为缺省值。1：是最优折扣最优折扣：在商务折扣、伙伴折扣中选择（优惠金额最大的折扣为最优，优惠金额相等则按此顺序排优先级），促销折扣，折扣券不参与最优折扣的计算。

        :return: The best_offer of this OptionalDiscountRatingResult.
        :rtype: int
        """
        return self._best_offer

    @best_offer.setter
    def best_offer(self, best_offer):
        r"""Sets the best_offer of this OptionalDiscountRatingResult.

        是否为最优折扣。 0：不是最优折扣，为缺省值。1：是最优折扣最优折扣：在商务折扣、伙伴折扣中选择（优惠金额最大的折扣为最优，优惠金额相等则按此顺序排优先级），促销折扣，折扣券不参与最优折扣的计算。

        :param best_offer: The best_offer of this OptionalDiscountRatingResult.
        :type best_offer: int
        """
        self._best_offer = best_offer

    @property
    def product_rating_results(self):
        r"""Gets the product_rating_results of this OptionalDiscountRatingResult.

        产品询价结果，具体参见PeriodProductRatingResult。

        :return: The product_rating_results of this OptionalDiscountRatingResult.
        :rtype: list[:class:`huaweicloudsdkbssintl.v2.PeriodProductRatingResult`]
        """
        return self._product_rating_results

    @product_rating_results.setter
    def product_rating_results(self, product_rating_results):
        r"""Sets the product_rating_results of this OptionalDiscountRatingResult.

        产品询价结果，具体参见PeriodProductRatingResult。

        :param product_rating_results: The product_rating_results of this OptionalDiscountRatingResult.
        :type product_rating_results: list[:class:`huaweicloudsdkbssintl.v2.PeriodProductRatingResult`]
        """
        self._product_rating_results = product_rating_results

    @property
    def installment_official_website_amount(self):
        r"""Gets the installment_official_website_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的官网价。

        :return: The installment_official_website_amount of this OptionalDiscountRatingResult.
        :rtype: str
        """
        return self._installment_official_website_amount

    @installment_official_website_amount.setter
    def installment_official_website_amount(self, installment_official_website_amount):
        r"""Sets the installment_official_website_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的官网价。

        :param installment_official_website_amount: The installment_official_website_amount of this OptionalDiscountRatingResult.
        :type installment_official_website_amount: str
        """
        self._installment_official_website_amount = installment_official_website_amount

    @property
    def installment_official_discount_amount(self):
        r"""Gets the installment_official_discount_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的折扣价。

        :return: The installment_official_discount_amount of this OptionalDiscountRatingResult.
        :rtype: str
        """
        return self._installment_official_discount_amount

    @installment_official_discount_amount.setter
    def installment_official_discount_amount(self, installment_official_discount_amount):
        r"""Sets the installment_official_discount_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的折扣价。

        :param installment_official_discount_amount: The installment_official_discount_amount of this OptionalDiscountRatingResult.
        :type installment_official_discount_amount: str
        """
        self._installment_official_discount_amount = installment_official_discount_amount

    @property
    def installment_amount(self):
        r"""Gets the installment_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的成交价。 说明：分期金额的成交价=分期金额的官网价-分期金额的折扣价。

        :return: The installment_amount of this OptionalDiscountRatingResult.
        :rtype: str
        """
        return self._installment_amount

    @installment_amount.setter
    def installment_amount(self, installment_amount):
        r"""Sets the installment_amount of this OptionalDiscountRatingResult.

        固定分期价格场景下，分期金额的成交价。 说明：分期金额的成交价=分期金额的官网价-分期金额的折扣价。

        :param installment_amount: The installment_amount of this OptionalDiscountRatingResult.
        :type installment_amount: str
        """
        self._installment_amount = installment_amount

    @property
    def installment_period_type(self):
        r"""Gets the installment_period_type of this OptionalDiscountRatingResult.

        分期付款的周期类型。 2：月

        :return: The installment_period_type of this OptionalDiscountRatingResult.
        :rtype: int
        """
        return self._installment_period_type

    @installment_period_type.setter
    def installment_period_type(self, installment_period_type):
        r"""Sets the installment_period_type of this OptionalDiscountRatingResult.

        分期付款的周期类型。 2：月

        :param installment_period_type: The installment_period_type of this OptionalDiscountRatingResult.
        :type installment_period_type: int
        """
        self._installment_period_type = installment_period_type

    @property
    def segment_installment_amounts(self):
        r"""Gets the segment_installment_amounts of this OptionalDiscountRatingResult.

        不固定分期价格场景下，分期金额信息，具体参见表SegmentInstallmentAmount。

        :return: The segment_installment_amounts of this OptionalDiscountRatingResult.
        :rtype: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentAmount`]
        """
        return self._segment_installment_amounts

    @segment_installment_amounts.setter
    def segment_installment_amounts(self, segment_installment_amounts):
        r"""Sets the segment_installment_amounts of this OptionalDiscountRatingResult.

        不固定分期价格场景下，分期金额信息，具体参见表SegmentInstallmentAmount。

        :param segment_installment_amounts: The segment_installment_amounts of this OptionalDiscountRatingResult.
        :type segment_installment_amounts: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentAmount`]
        """
        self._segment_installment_amounts = segment_installment_amounts

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, OptionalDiscountRatingResult):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
