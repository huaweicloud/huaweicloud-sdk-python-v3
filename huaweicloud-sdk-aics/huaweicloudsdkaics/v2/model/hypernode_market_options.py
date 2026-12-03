# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class HypernodeMarketOptions:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'charging_mode': 'str',
        'is_auto_pay': 'bool',
        'is_auto_renew': 'bool',
        'period_num': 'int',
        'period_type': 'str',
        'cloudservice_console_url': 'str',
        'promotion_info': 'str'
    }

    attribute_map = {
        'charging_mode': 'charging_mode',
        'is_auto_pay': 'is_auto_pay',
        'is_auto_renew': 'is_auto_renew',
        'period_num': 'period_num',
        'period_type': 'period_type',
        'cloudservice_console_url': 'cloudservice_console_url',
        'promotion_info': 'promotion_info'
    }

    def __init__(self, charging_mode=None, is_auto_pay=None, is_auto_renew=None, period_num=None, period_type=None, cloudservice_console_url=None, promotion_info=None):
        r"""HypernodeMarketOptions

        The model defined in huaweicloud sdk

        :param charging_mode: **参数解释**: 付费类型。 **约束限制**: 不涉及。 **取值范围**:  - prePaid: 包周期付费。 - postPaid: 按需付费。  **默认取值**: prePaid。 
        :type charging_mode: str
        :param is_auto_pay: **参数解释**: 是否自动支付。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动支付。 - false: 不自动支付。  **默认取值**: false。 
        :type is_auto_pay: bool
        :param is_auto_renew: **参数解释**: 是否自动续费。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动续费。 - false: 不自动续费。  **默认取值**: false。 
        :type is_auto_renew: bool
        :param period_num: **参数解释**: 订购周期数量。 **约束限制**: 按订购周期类型限制： - 包月（period_type&#x3D;MONTH）：1~9 - 包年（period_type&#x3D;YEAR）：1~5 **取值范围**: 包月：1~9；包年：1~5。 **默认取值**: 不涉及。 
        :type period_num: int
        :param period_type: **参数解释**: 订购周期类型。 **约束限制**: 不涉及。 **取值范围**:  - MONTH: 月。 - YEAR: 年。  **默认取值**: 不涉及。 
        :type period_type: str
        :param cloudservice_console_url: **参数解释**: CBC传递的云服务控制台URL地址。 **约束限制**: 仅CBC付费完成后，需要跳转对应console界面场景使用。 **取值范围**: 长度为1-1024。 **默认取值**: 不涉及。 
        :type cloudservice_console_url: str
        :param promotion_info: **参数解释**: 折扣信息。 **约束限制**: 不涉及。 **取值范围**: 长度为1-64。 **默认取值**: 不涉及。 
        :type promotion_info: str
        """
        
        

        self._charging_mode = None
        self._is_auto_pay = None
        self._is_auto_renew = None
        self._period_num = None
        self._period_type = None
        self._cloudservice_console_url = None
        self._promotion_info = None
        self.discriminator = None

        self.charging_mode = charging_mode
        if is_auto_pay is not None:
            self.is_auto_pay = is_auto_pay
        if is_auto_renew is not None:
            self.is_auto_renew = is_auto_renew
        if period_num is not None:
            self.period_num = period_num
        if period_type is not None:
            self.period_type = period_type
        if cloudservice_console_url is not None:
            self.cloudservice_console_url = cloudservice_console_url
        if promotion_info is not None:
            self.promotion_info = promotion_info

    @property
    def charging_mode(self):
        r"""Gets the charging_mode of this HypernodeMarketOptions.

        **参数解释**: 付费类型。 **约束限制**: 不涉及。 **取值范围**:  - prePaid: 包周期付费。 - postPaid: 按需付费。  **默认取值**: prePaid。 

        :return: The charging_mode of this HypernodeMarketOptions.
        :rtype: str
        """
        return self._charging_mode

    @charging_mode.setter
    def charging_mode(self, charging_mode):
        r"""Sets the charging_mode of this HypernodeMarketOptions.

        **参数解释**: 付费类型。 **约束限制**: 不涉及。 **取值范围**:  - prePaid: 包周期付费。 - postPaid: 按需付费。  **默认取值**: prePaid。 

        :param charging_mode: The charging_mode of this HypernodeMarketOptions.
        :type charging_mode: str
        """
        self._charging_mode = charging_mode

    @property
    def is_auto_pay(self):
        r"""Gets the is_auto_pay of this HypernodeMarketOptions.

        **参数解释**: 是否自动支付。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动支付。 - false: 不自动支付。  **默认取值**: false。 

        :return: The is_auto_pay of this HypernodeMarketOptions.
        :rtype: bool
        """
        return self._is_auto_pay

    @is_auto_pay.setter
    def is_auto_pay(self, is_auto_pay):
        r"""Sets the is_auto_pay of this HypernodeMarketOptions.

        **参数解释**: 是否自动支付。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动支付。 - false: 不自动支付。  **默认取值**: false。 

        :param is_auto_pay: The is_auto_pay of this HypernodeMarketOptions.
        :type is_auto_pay: bool
        """
        self._is_auto_pay = is_auto_pay

    @property
    def is_auto_renew(self):
        r"""Gets the is_auto_renew of this HypernodeMarketOptions.

        **参数解释**: 是否自动续费。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动续费。 - false: 不自动续费。  **默认取值**: false。 

        :return: The is_auto_renew of this HypernodeMarketOptions.
        :rtype: bool
        """
        return self._is_auto_renew

    @is_auto_renew.setter
    def is_auto_renew(self, is_auto_renew):
        r"""Sets the is_auto_renew of this HypernodeMarketOptions.

        **参数解释**: 是否自动续费。 **约束限制**: 不涉及。 **取值范围**:  - true: 自动续费。 - false: 不自动续费。  **默认取值**: false。 

        :param is_auto_renew: The is_auto_renew of this HypernodeMarketOptions.
        :type is_auto_renew: bool
        """
        self._is_auto_renew = is_auto_renew

    @property
    def period_num(self):
        r"""Gets the period_num of this HypernodeMarketOptions.

        **参数解释**: 订购周期数量。 **约束限制**: 按订购周期类型限制： - 包月（period_type=MONTH）：1~9 - 包年（period_type=YEAR）：1~5 **取值范围**: 包月：1~9；包年：1~5。 **默认取值**: 不涉及。 

        :return: The period_num of this HypernodeMarketOptions.
        :rtype: int
        """
        return self._period_num

    @period_num.setter
    def period_num(self, period_num):
        r"""Sets the period_num of this HypernodeMarketOptions.

        **参数解释**: 订购周期数量。 **约束限制**: 按订购周期类型限制： - 包月（period_type=MONTH）：1~9 - 包年（period_type=YEAR）：1~5 **取值范围**: 包月：1~9；包年：1~5。 **默认取值**: 不涉及。 

        :param period_num: The period_num of this HypernodeMarketOptions.
        :type period_num: int
        """
        self._period_num = period_num

    @property
    def period_type(self):
        r"""Gets the period_type of this HypernodeMarketOptions.

        **参数解释**: 订购周期类型。 **约束限制**: 不涉及。 **取值范围**:  - MONTH: 月。 - YEAR: 年。  **默认取值**: 不涉及。 

        :return: The period_type of this HypernodeMarketOptions.
        :rtype: str
        """
        return self._period_type

    @period_type.setter
    def period_type(self, period_type):
        r"""Sets the period_type of this HypernodeMarketOptions.

        **参数解释**: 订购周期类型。 **约束限制**: 不涉及。 **取值范围**:  - MONTH: 月。 - YEAR: 年。  **默认取值**: 不涉及。 

        :param period_type: The period_type of this HypernodeMarketOptions.
        :type period_type: str
        """
        self._period_type = period_type

    @property
    def cloudservice_console_url(self):
        r"""Gets the cloudservice_console_url of this HypernodeMarketOptions.

        **参数解释**: CBC传递的云服务控制台URL地址。 **约束限制**: 仅CBC付费完成后，需要跳转对应console界面场景使用。 **取值范围**: 长度为1-1024。 **默认取值**: 不涉及。 

        :return: The cloudservice_console_url of this HypernodeMarketOptions.
        :rtype: str
        """
        return self._cloudservice_console_url

    @cloudservice_console_url.setter
    def cloudservice_console_url(self, cloudservice_console_url):
        r"""Sets the cloudservice_console_url of this HypernodeMarketOptions.

        **参数解释**: CBC传递的云服务控制台URL地址。 **约束限制**: 仅CBC付费完成后，需要跳转对应console界面场景使用。 **取值范围**: 长度为1-1024。 **默认取值**: 不涉及。 

        :param cloudservice_console_url: The cloudservice_console_url of this HypernodeMarketOptions.
        :type cloudservice_console_url: str
        """
        self._cloudservice_console_url = cloudservice_console_url

    @property
    def promotion_info(self):
        r"""Gets the promotion_info of this HypernodeMarketOptions.

        **参数解释**: 折扣信息。 **约束限制**: 不涉及。 **取值范围**: 长度为1-64。 **默认取值**: 不涉及。 

        :return: The promotion_info of this HypernodeMarketOptions.
        :rtype: str
        """
        return self._promotion_info

    @promotion_info.setter
    def promotion_info(self, promotion_info):
        r"""Sets the promotion_info of this HypernodeMarketOptions.

        **参数解释**: 折扣信息。 **约束限制**: 不涉及。 **取值范围**: 长度为1-64。 **默认取值**: 不涉及。 

        :param promotion_info: The promotion_info of this HypernodeMarketOptions.
        :type promotion_info: str
        """
        self._promotion_info = promotion_info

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
        if not isinstance(other, HypernodeMarketOptions):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
