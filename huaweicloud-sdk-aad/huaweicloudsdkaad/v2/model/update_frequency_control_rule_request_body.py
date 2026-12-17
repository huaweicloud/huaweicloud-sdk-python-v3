# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateFrequencyControlRuleRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'limit_num': 'int',
        'limit_period': 'int',
        'lock_time': 'int',
        'tag_type': 'str',
        'tag_index': 'str',
        'tag_condition': 'TagCondition',
        'action': 'ActionInfo',
        'conditions': 'list[FrequencyControlCondition]',
        'unlock_num': 'int',
        'domain_aggregation': 'bool',
        'region_aggregation': 'bool',
        'captcha_lock_time': 'int'
    }

    attribute_map = {
        'name': 'name',
        'limit_num': 'limit_num',
        'limit_period': 'limit_period',
        'lock_time': 'lock_time',
        'tag_type': 'tag_type',
        'tag_index': 'tag_index',
        'tag_condition': 'tag_condition',
        'action': 'action',
        'conditions': 'conditions',
        'unlock_num': 'unlock_num',
        'domain_aggregation': 'domain_aggregation',
        'region_aggregation': 'region_aggregation',
        'captcha_lock_time': 'captcha_lock_time'
    }

    def __init__(self, name=None, limit_num=None, limit_period=None, lock_time=None, tag_type=None, tag_index=None, tag_condition=None, action=None, conditions=None, unlock_num=None, domain_aggregation=None, region_aggregation=None, captcha_lock_time=None):
        r"""UpdateFrequencyControlRuleRequestBody

        The model defined in huaweicloud sdk

        :param name: 规则名称。只能由中文、字母、数字、下划线、连字符、冒号和英文句号组成，且不能超过128个字符长度。
        :type name: str
        :param limit_num: 限速频率，单位为次，范围为1~2147483647（即2^31-1）。
        :type limit_num: int
        :param limit_period: 限速周期，单位为秒，范围1~3600。
        :type limit_period: int
        :param lock_time: 阻断时长，单位为秒，范围0~65535。仅防护动作为阻断（BLOCK）时生效。
        :type lock_time: int
        :param tag_type: 限速模式：源限速、目的限速。 源限速： - ip：IP限速，根据IP区分单个Web访问者。 - cookie：用户限速，根据Cookie键值区分单个Web访问者。 - header：用户限速，根据Header区分单个Web访问者。 - other：根据Referer（自定义请求访问的来源）字段区分单个Web访问者。  目的限速： - policy：策略限速。 - domain：域名限速。 - url：url限速。
        :type tag_type: str
        :param tag_index: 用户标识，当限速模式为用户限速（cookie或header）时，需要传该参数。只能由字母、数字、下划线、连字符和英文句号组成，且不能超过2048个字符长度。 选择cookie时，设置cookie字段名，即用户需要根据网站实际情况配置唯一可识别Web访问者的cookie中的某属性变量名。用户标识的cookie，不支持正则，必须完全匹配。例如：如果网站使用cookie中的某个字段name唯一标识用户，那么可以选取name字段来区分Web访问者。 选择header时，设置需要防护的自定义HTTP首部，即用户需要根据网站实际情况配置可识别Web访问者的HTTP首部。
        :type tag_index: str
        :param tag_condition: 
        :type tag_condition: :class:`huaweicloudsdkaad.v2.TagCondition`
        :param action: 
        :type action: :class:`huaweicloudsdkaad.v2.ActionInfo`
        :param conditions: 限速条件。
        :type conditions: list[:class:`huaweicloudsdkaad.v2.FrequencyControlCondition`]
        :param unlock_num: 放行频率，单位为次，范围为0~limit_num值，周期同限速周期。当防护动作类型为dynamic_block（动态阻断）时，传该字段必填数。
        :type unlock_num: int
        :param domain_aggregation: 域名聚合统计。不支持策略限速。 - true：开启。 - false：关闭。
        :type domain_aggregation: bool
        :param region_aggregation: 全局计数。仅支持源限速，目的限速模式下默认开启。 - true：开启。 - false：关闭。
        :type region_aggregation: bool
        :param captcha_lock_time: 锁定验证。防护动作为人机验证时，可设置锁定验证时间。当人机验证未通过，在设定时间内的访问都要进行验证。 输入值必须在0到3600之间，当值大于0时，不能小于limit_period限速周期。
        :type captcha_lock_time: int
        """
        
        

        self._name = None
        self._limit_num = None
        self._limit_period = None
        self._lock_time = None
        self._tag_type = None
        self._tag_index = None
        self._tag_condition = None
        self._action = None
        self._conditions = None
        self._unlock_num = None
        self._domain_aggregation = None
        self._region_aggregation = None
        self._captcha_lock_time = None
        self.discriminator = None

        self.name = name
        self.limit_num = limit_num
        self.limit_period = limit_period
        if lock_time is not None:
            self.lock_time = lock_time
        self.tag_type = tag_type
        if tag_index is not None:
            self.tag_index = tag_index
        if tag_condition is not None:
            self.tag_condition = tag_condition
        self.action = action
        self.conditions = conditions
        if unlock_num is not None:
            self.unlock_num = unlock_num
        self.domain_aggregation = domain_aggregation
        if region_aggregation is not None:
            self.region_aggregation = region_aggregation
        if captcha_lock_time is not None:
            self.captcha_lock_time = captcha_lock_time

    @property
    def name(self):
        r"""Gets the name of this UpdateFrequencyControlRuleRequestBody.

        规则名称。只能由中文、字母、数字、下划线、连字符、冒号和英文句号组成，且不能超过128个字符长度。

        :return: The name of this UpdateFrequencyControlRuleRequestBody.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateFrequencyControlRuleRequestBody.

        规则名称。只能由中文、字母、数字、下划线、连字符、冒号和英文句号组成，且不能超过128个字符长度。

        :param name: The name of this UpdateFrequencyControlRuleRequestBody.
        :type name: str
        """
        self._name = name

    @property
    def limit_num(self):
        r"""Gets the limit_num of this UpdateFrequencyControlRuleRequestBody.

        限速频率，单位为次，范围为1~2147483647（即2^31-1）。

        :return: The limit_num of this UpdateFrequencyControlRuleRequestBody.
        :rtype: int
        """
        return self._limit_num

    @limit_num.setter
    def limit_num(self, limit_num):
        r"""Sets the limit_num of this UpdateFrequencyControlRuleRequestBody.

        限速频率，单位为次，范围为1~2147483647（即2^31-1）。

        :param limit_num: The limit_num of this UpdateFrequencyControlRuleRequestBody.
        :type limit_num: int
        """
        self._limit_num = limit_num

    @property
    def limit_period(self):
        r"""Gets the limit_period of this UpdateFrequencyControlRuleRequestBody.

        限速周期，单位为秒，范围1~3600。

        :return: The limit_period of this UpdateFrequencyControlRuleRequestBody.
        :rtype: int
        """
        return self._limit_period

    @limit_period.setter
    def limit_period(self, limit_period):
        r"""Sets the limit_period of this UpdateFrequencyControlRuleRequestBody.

        限速周期，单位为秒，范围1~3600。

        :param limit_period: The limit_period of this UpdateFrequencyControlRuleRequestBody.
        :type limit_period: int
        """
        self._limit_period = limit_period

    @property
    def lock_time(self):
        r"""Gets the lock_time of this UpdateFrequencyControlRuleRequestBody.

        阻断时长，单位为秒，范围0~65535。仅防护动作为阻断（BLOCK）时生效。

        :return: The lock_time of this UpdateFrequencyControlRuleRequestBody.
        :rtype: int
        """
        return self._lock_time

    @lock_time.setter
    def lock_time(self, lock_time):
        r"""Sets the lock_time of this UpdateFrequencyControlRuleRequestBody.

        阻断时长，单位为秒，范围0~65535。仅防护动作为阻断（BLOCK）时生效。

        :param lock_time: The lock_time of this UpdateFrequencyControlRuleRequestBody.
        :type lock_time: int
        """
        self._lock_time = lock_time

    @property
    def tag_type(self):
        r"""Gets the tag_type of this UpdateFrequencyControlRuleRequestBody.

        限速模式：源限速、目的限速。 源限速： - ip：IP限速，根据IP区分单个Web访问者。 - cookie：用户限速，根据Cookie键值区分单个Web访问者。 - header：用户限速，根据Header区分单个Web访问者。 - other：根据Referer（自定义请求访问的来源）字段区分单个Web访问者。  目的限速： - policy：策略限速。 - domain：域名限速。 - url：url限速。

        :return: The tag_type of this UpdateFrequencyControlRuleRequestBody.
        :rtype: str
        """
        return self._tag_type

    @tag_type.setter
    def tag_type(self, tag_type):
        r"""Sets the tag_type of this UpdateFrequencyControlRuleRequestBody.

        限速模式：源限速、目的限速。 源限速： - ip：IP限速，根据IP区分单个Web访问者。 - cookie：用户限速，根据Cookie键值区分单个Web访问者。 - header：用户限速，根据Header区分单个Web访问者。 - other：根据Referer（自定义请求访问的来源）字段区分单个Web访问者。  目的限速： - policy：策略限速。 - domain：域名限速。 - url：url限速。

        :param tag_type: The tag_type of this UpdateFrequencyControlRuleRequestBody.
        :type tag_type: str
        """
        self._tag_type = tag_type

    @property
    def tag_index(self):
        r"""Gets the tag_index of this UpdateFrequencyControlRuleRequestBody.

        用户标识，当限速模式为用户限速（cookie或header）时，需要传该参数。只能由字母、数字、下划线、连字符和英文句号组成，且不能超过2048个字符长度。 选择cookie时，设置cookie字段名，即用户需要根据网站实际情况配置唯一可识别Web访问者的cookie中的某属性变量名。用户标识的cookie，不支持正则，必须完全匹配。例如：如果网站使用cookie中的某个字段name唯一标识用户，那么可以选取name字段来区分Web访问者。 选择header时，设置需要防护的自定义HTTP首部，即用户需要根据网站实际情况配置可识别Web访问者的HTTP首部。

        :return: The tag_index of this UpdateFrequencyControlRuleRequestBody.
        :rtype: str
        """
        return self._tag_index

    @tag_index.setter
    def tag_index(self, tag_index):
        r"""Sets the tag_index of this UpdateFrequencyControlRuleRequestBody.

        用户标识，当限速模式为用户限速（cookie或header）时，需要传该参数。只能由字母、数字、下划线、连字符和英文句号组成，且不能超过2048个字符长度。 选择cookie时，设置cookie字段名，即用户需要根据网站实际情况配置唯一可识别Web访问者的cookie中的某属性变量名。用户标识的cookie，不支持正则，必须完全匹配。例如：如果网站使用cookie中的某个字段name唯一标识用户，那么可以选取name字段来区分Web访问者。 选择header时，设置需要防护的自定义HTTP首部，即用户需要根据网站实际情况配置可识别Web访问者的HTTP首部。

        :param tag_index: The tag_index of this UpdateFrequencyControlRuleRequestBody.
        :type tag_index: str
        """
        self._tag_index = tag_index

    @property
    def tag_condition(self):
        r"""Gets the tag_condition of this UpdateFrequencyControlRuleRequestBody.

        :return: The tag_condition of this UpdateFrequencyControlRuleRequestBody.
        :rtype: :class:`huaweicloudsdkaad.v2.TagCondition`
        """
        return self._tag_condition

    @tag_condition.setter
    def tag_condition(self, tag_condition):
        r"""Sets the tag_condition of this UpdateFrequencyControlRuleRequestBody.

        :param tag_condition: The tag_condition of this UpdateFrequencyControlRuleRequestBody.
        :type tag_condition: :class:`huaweicloudsdkaad.v2.TagCondition`
        """
        self._tag_condition = tag_condition

    @property
    def action(self):
        r"""Gets the action of this UpdateFrequencyControlRuleRequestBody.

        :return: The action of this UpdateFrequencyControlRuleRequestBody.
        :rtype: :class:`huaweicloudsdkaad.v2.ActionInfo`
        """
        return self._action

    @action.setter
    def action(self, action):
        r"""Sets the action of this UpdateFrequencyControlRuleRequestBody.

        :param action: The action of this UpdateFrequencyControlRuleRequestBody.
        :type action: :class:`huaweicloudsdkaad.v2.ActionInfo`
        """
        self._action = action

    @property
    def conditions(self):
        r"""Gets the conditions of this UpdateFrequencyControlRuleRequestBody.

        限速条件。

        :return: The conditions of this UpdateFrequencyControlRuleRequestBody.
        :rtype: list[:class:`huaweicloudsdkaad.v2.FrequencyControlCondition`]
        """
        return self._conditions

    @conditions.setter
    def conditions(self, conditions):
        r"""Sets the conditions of this UpdateFrequencyControlRuleRequestBody.

        限速条件。

        :param conditions: The conditions of this UpdateFrequencyControlRuleRequestBody.
        :type conditions: list[:class:`huaweicloudsdkaad.v2.FrequencyControlCondition`]
        """
        self._conditions = conditions

    @property
    def unlock_num(self):
        r"""Gets the unlock_num of this UpdateFrequencyControlRuleRequestBody.

        放行频率，单位为次，范围为0~limit_num值，周期同限速周期。当防护动作类型为dynamic_block（动态阻断）时，传该字段必填数。

        :return: The unlock_num of this UpdateFrequencyControlRuleRequestBody.
        :rtype: int
        """
        return self._unlock_num

    @unlock_num.setter
    def unlock_num(self, unlock_num):
        r"""Sets the unlock_num of this UpdateFrequencyControlRuleRequestBody.

        放行频率，单位为次，范围为0~limit_num值，周期同限速周期。当防护动作类型为dynamic_block（动态阻断）时，传该字段必填数。

        :param unlock_num: The unlock_num of this UpdateFrequencyControlRuleRequestBody.
        :type unlock_num: int
        """
        self._unlock_num = unlock_num

    @property
    def domain_aggregation(self):
        r"""Gets the domain_aggregation of this UpdateFrequencyControlRuleRequestBody.

        域名聚合统计。不支持策略限速。 - true：开启。 - false：关闭。

        :return: The domain_aggregation of this UpdateFrequencyControlRuleRequestBody.
        :rtype: bool
        """
        return self._domain_aggregation

    @domain_aggregation.setter
    def domain_aggregation(self, domain_aggregation):
        r"""Sets the domain_aggregation of this UpdateFrequencyControlRuleRequestBody.

        域名聚合统计。不支持策略限速。 - true：开启。 - false：关闭。

        :param domain_aggregation: The domain_aggregation of this UpdateFrequencyControlRuleRequestBody.
        :type domain_aggregation: bool
        """
        self._domain_aggregation = domain_aggregation

    @property
    def region_aggregation(self):
        r"""Gets the region_aggregation of this UpdateFrequencyControlRuleRequestBody.

        全局计数。仅支持源限速，目的限速模式下默认开启。 - true：开启。 - false：关闭。

        :return: The region_aggregation of this UpdateFrequencyControlRuleRequestBody.
        :rtype: bool
        """
        return self._region_aggregation

    @region_aggregation.setter
    def region_aggregation(self, region_aggregation):
        r"""Sets the region_aggregation of this UpdateFrequencyControlRuleRequestBody.

        全局计数。仅支持源限速，目的限速模式下默认开启。 - true：开启。 - false：关闭。

        :param region_aggregation: The region_aggregation of this UpdateFrequencyControlRuleRequestBody.
        :type region_aggregation: bool
        """
        self._region_aggregation = region_aggregation

    @property
    def captcha_lock_time(self):
        r"""Gets the captcha_lock_time of this UpdateFrequencyControlRuleRequestBody.

        锁定验证。防护动作为人机验证时，可设置锁定验证时间。当人机验证未通过，在设定时间内的访问都要进行验证。 输入值必须在0到3600之间，当值大于0时，不能小于limit_period限速周期。

        :return: The captcha_lock_time of this UpdateFrequencyControlRuleRequestBody.
        :rtype: int
        """
        return self._captcha_lock_time

    @captcha_lock_time.setter
    def captcha_lock_time(self, captcha_lock_time):
        r"""Sets the captcha_lock_time of this UpdateFrequencyControlRuleRequestBody.

        锁定验证。防护动作为人机验证时，可设置锁定验证时间。当人机验证未通过，在设定时间内的访问都要进行验证。 输入值必须在0到3600之间，当值大于0时，不能小于limit_period限速周期。

        :param captcha_lock_time: The captcha_lock_time of this UpdateFrequencyControlRuleRequestBody.
        :type captcha_lock_time: int
        """
        self._captcha_lock_time = captcha_lock_time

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
        if not isinstance(other, UpdateFrequencyControlRuleRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
