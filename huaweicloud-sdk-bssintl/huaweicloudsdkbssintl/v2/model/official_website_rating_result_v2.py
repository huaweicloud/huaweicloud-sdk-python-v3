# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class OfficialWebsiteRatingResultV2:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'official_website_amount': 'str',
        'installment_official_website_amount': 'str',
        'installment_period_type': 'int',
        'segment_installment_official_website_amounts': 'list[SegmentInstallmentOfficialWebsiteAmount]'
    }

    attribute_map = {
        'official_website_amount': 'official_website_amount',
        'installment_official_website_amount': 'installment_official_website_amount',
        'installment_period_type': 'installment_period_type',
        'segment_installment_official_website_amounts': 'segment_installment_official_website_amounts'
    }

    def __init__(self, official_website_amount=None, installment_official_website_amount=None, installment_period_type=None, segment_installment_official_website_amounts=None):
        r"""OfficialWebsiteRatingResultV2

        The model defined in huaweicloud sdk

        :param official_website_amount: 官网价格。单位为美元
        :type official_website_amount: str
        :param installment_official_website_amount: 固定分期价格场景下，分期金额的官网价。
        :type installment_official_website_amount: str
        :param installment_period_type: 分期付款的周期类型。2：月
        :type installment_period_type: int
        :param segment_installment_official_website_amounts: 不固定分期价格场景下，分期金额官网价信息，具体参见表SegmentInstallmentOfficialWebsiteAmount。
        :type segment_installment_official_website_amounts: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentOfficialWebsiteAmount`]
        """
        
        

        self._official_website_amount = None
        self._installment_official_website_amount = None
        self._installment_period_type = None
        self._segment_installment_official_website_amounts = None
        self.discriminator = None

        if official_website_amount is not None:
            self.official_website_amount = official_website_amount
        if installment_official_website_amount is not None:
            self.installment_official_website_amount = installment_official_website_amount
        if installment_period_type is not None:
            self.installment_period_type = installment_period_type
        if segment_installment_official_website_amounts is not None:
            self.segment_installment_official_website_amounts = segment_installment_official_website_amounts

    @property
    def official_website_amount(self):
        r"""Gets the official_website_amount of this OfficialWebsiteRatingResultV2.

        官网价格。单位为美元

        :return: The official_website_amount of this OfficialWebsiteRatingResultV2.
        :rtype: str
        """
        return self._official_website_amount

    @official_website_amount.setter
    def official_website_amount(self, official_website_amount):
        r"""Sets the official_website_amount of this OfficialWebsiteRatingResultV2.

        官网价格。单位为美元

        :param official_website_amount: The official_website_amount of this OfficialWebsiteRatingResultV2.
        :type official_website_amount: str
        """
        self._official_website_amount = official_website_amount

    @property
    def installment_official_website_amount(self):
        r"""Gets the installment_official_website_amount of this OfficialWebsiteRatingResultV2.

        固定分期价格场景下，分期金额的官网价。

        :return: The installment_official_website_amount of this OfficialWebsiteRatingResultV2.
        :rtype: str
        """
        return self._installment_official_website_amount

    @installment_official_website_amount.setter
    def installment_official_website_amount(self, installment_official_website_amount):
        r"""Sets the installment_official_website_amount of this OfficialWebsiteRatingResultV2.

        固定分期价格场景下，分期金额的官网价。

        :param installment_official_website_amount: The installment_official_website_amount of this OfficialWebsiteRatingResultV2.
        :type installment_official_website_amount: str
        """
        self._installment_official_website_amount = installment_official_website_amount

    @property
    def installment_period_type(self):
        r"""Gets the installment_period_type of this OfficialWebsiteRatingResultV2.

        分期付款的周期类型。2：月

        :return: The installment_period_type of this OfficialWebsiteRatingResultV2.
        :rtype: int
        """
        return self._installment_period_type

    @installment_period_type.setter
    def installment_period_type(self, installment_period_type):
        r"""Sets the installment_period_type of this OfficialWebsiteRatingResultV2.

        分期付款的周期类型。2：月

        :param installment_period_type: The installment_period_type of this OfficialWebsiteRatingResultV2.
        :type installment_period_type: int
        """
        self._installment_period_type = installment_period_type

    @property
    def segment_installment_official_website_amounts(self):
        r"""Gets the segment_installment_official_website_amounts of this OfficialWebsiteRatingResultV2.

        不固定分期价格场景下，分期金额官网价信息，具体参见表SegmentInstallmentOfficialWebsiteAmount。

        :return: The segment_installment_official_website_amounts of this OfficialWebsiteRatingResultV2.
        :rtype: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentOfficialWebsiteAmount`]
        """
        return self._segment_installment_official_website_amounts

    @segment_installment_official_website_amounts.setter
    def segment_installment_official_website_amounts(self, segment_installment_official_website_amounts):
        r"""Sets the segment_installment_official_website_amounts of this OfficialWebsiteRatingResultV2.

        不固定分期价格场景下，分期金额官网价信息，具体参见表SegmentInstallmentOfficialWebsiteAmount。

        :param segment_installment_official_website_amounts: The segment_installment_official_website_amounts of this OfficialWebsiteRatingResultV2.
        :type segment_installment_official_website_amounts: list[:class:`huaweicloudsdkbssintl.v2.SegmentInstallmentOfficialWebsiteAmount`]
        """
        self._segment_installment_official_website_amounts = segment_installment_official_website_amounts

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
        if not isinstance(other, OfficialWebsiteRatingResultV2):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
