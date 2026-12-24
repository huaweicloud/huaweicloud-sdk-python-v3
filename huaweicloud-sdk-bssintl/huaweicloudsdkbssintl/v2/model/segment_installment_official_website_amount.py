# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class SegmentInstallmentOfficialWebsiteAmount:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'installment_official_website_amount': 'str',
        'start_period': 'int',
        'end_period': 'int'
    }

    attribute_map = {
        'installment_official_website_amount': 'installment_official_website_amount',
        'start_period': 'start_period',
        'end_period': 'end_period'
    }

    def __init__(self, installment_official_website_amount=None, start_period=None, end_period=None):
        r"""SegmentInstallmentOfficialWebsiteAmount

        The model defined in huaweicloud sdk

        :param installment_official_website_amount: 分期金额的官网价
        :type installment_official_website_amount: str
        :param start_period: 分段起始周期
        :type start_period: int
        :param end_period: 分段结束周期
        :type end_period: int
        """
        
        

        self._installment_official_website_amount = None
        self._start_period = None
        self._end_period = None
        self.discriminator = None

        if installment_official_website_amount is not None:
            self.installment_official_website_amount = installment_official_website_amount
        if start_period is not None:
            self.start_period = start_period
        if end_period is not None:
            self.end_period = end_period

    @property
    def installment_official_website_amount(self):
        r"""Gets the installment_official_website_amount of this SegmentInstallmentOfficialWebsiteAmount.

        分期金额的官网价

        :return: The installment_official_website_amount of this SegmentInstallmentOfficialWebsiteAmount.
        :rtype: str
        """
        return self._installment_official_website_amount

    @installment_official_website_amount.setter
    def installment_official_website_amount(self, installment_official_website_amount):
        r"""Sets the installment_official_website_amount of this SegmentInstallmentOfficialWebsiteAmount.

        分期金额的官网价

        :param installment_official_website_amount: The installment_official_website_amount of this SegmentInstallmentOfficialWebsiteAmount.
        :type installment_official_website_amount: str
        """
        self._installment_official_website_amount = installment_official_website_amount

    @property
    def start_period(self):
        r"""Gets the start_period of this SegmentInstallmentOfficialWebsiteAmount.

        分段起始周期

        :return: The start_period of this SegmentInstallmentOfficialWebsiteAmount.
        :rtype: int
        """
        return self._start_period

    @start_period.setter
    def start_period(self, start_period):
        r"""Sets the start_period of this SegmentInstallmentOfficialWebsiteAmount.

        分段起始周期

        :param start_period: The start_period of this SegmentInstallmentOfficialWebsiteAmount.
        :type start_period: int
        """
        self._start_period = start_period

    @property
    def end_period(self):
        r"""Gets the end_period of this SegmentInstallmentOfficialWebsiteAmount.

        分段结束周期

        :return: The end_period of this SegmentInstallmentOfficialWebsiteAmount.
        :rtype: int
        """
        return self._end_period

    @end_period.setter
    def end_period(self, end_period):
        r"""Sets the end_period of this SegmentInstallmentOfficialWebsiteAmount.

        分段结束周期

        :param end_period: The end_period of this SegmentInstallmentOfficialWebsiteAmount.
        :type end_period: int
        """
        self._end_period = end_period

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
        if not isinstance(other, SegmentInstallmentOfficialWebsiteAmount):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
