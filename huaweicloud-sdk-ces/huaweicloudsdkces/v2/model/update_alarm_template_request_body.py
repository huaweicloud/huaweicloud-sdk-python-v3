# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateAlarmTemplateRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'template_name': 'str',
        'template_type': 'TemplateTypeUpdate',
        'template_description': 'str',
        'policies': 'list[UpdateAlarmTemplatePolicies]'
    }

    attribute_map = {
        'template_name': 'template_name',
        'template_type': 'template_type',
        'template_description': 'template_description',
        'policies': 'policies'
    }

    def __init__(self, template_name=None, template_type=None, template_description=None, policies=None):
        r"""UpdateAlarmTemplateRequestBody

        The model defined in huaweicloud sdk

        :param template_name: **参数解释**： 告警模板的名称。 **约束限制**： 不涉及。 **取值范围**： 可包含字母、数字、汉字、_、-、(、)、.、空格，长度为1到128个字符。           **默认取值**： 不涉及。 
        :type template_name: str
        :param template_type: 
        :type template_type: :class:`huaweicloudsdkces.v2.TemplateTypeUpdate`
        :param template_description: **参数解释**： 告警模板的描述。 **约束限制**： 不涉及。 **取值范围**： 长度范围0到256。 **默认取值**： 空字符串。 
        :type template_description: str
        :param policies: **参数解释**： 告警模板策略列表 **约束限制**： 列表长度1到1000。 
        :type policies: list[:class:`huaweicloudsdkces.v2.UpdateAlarmTemplatePolicies`]
        """
        
        

        self._template_name = None
        self._template_type = None
        self._template_description = None
        self._policies = None
        self.discriminator = None

        self.template_name = template_name
        if template_type is not None:
            self.template_type = template_type
        if template_description is not None:
            self.template_description = template_description
        self.policies = policies

    @property
    def template_name(self):
        r"""Gets the template_name of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板的名称。 **约束限制**： 不涉及。 **取值范围**： 可包含字母、数字、汉字、_、-、(、)、.、空格，长度为1到128个字符。           **默认取值**： 不涉及。 

        :return: The template_name of this UpdateAlarmTemplateRequestBody.
        :rtype: str
        """
        return self._template_name

    @template_name.setter
    def template_name(self, template_name):
        r"""Sets the template_name of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板的名称。 **约束限制**： 不涉及。 **取值范围**： 可包含字母、数字、汉字、_、-、(、)、.、空格，长度为1到128个字符。           **默认取值**： 不涉及。 

        :param template_name: The template_name of this UpdateAlarmTemplateRequestBody.
        :type template_name: str
        """
        self._template_name = template_name

    @property
    def template_type(self):
        r"""Gets the template_type of this UpdateAlarmTemplateRequestBody.

        :return: The template_type of this UpdateAlarmTemplateRequestBody.
        :rtype: :class:`huaweicloudsdkces.v2.TemplateTypeUpdate`
        """
        return self._template_type

    @template_type.setter
    def template_type(self, template_type):
        r"""Sets the template_type of this UpdateAlarmTemplateRequestBody.

        :param template_type: The template_type of this UpdateAlarmTemplateRequestBody.
        :type template_type: :class:`huaweicloudsdkces.v2.TemplateTypeUpdate`
        """
        self._template_type = template_type

    @property
    def template_description(self):
        r"""Gets the template_description of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板的描述。 **约束限制**： 不涉及。 **取值范围**： 长度范围0到256。 **默认取值**： 空字符串。 

        :return: The template_description of this UpdateAlarmTemplateRequestBody.
        :rtype: str
        """
        return self._template_description

    @template_description.setter
    def template_description(self, template_description):
        r"""Sets the template_description of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板的描述。 **约束限制**： 不涉及。 **取值范围**： 长度范围0到256。 **默认取值**： 空字符串。 

        :param template_description: The template_description of this UpdateAlarmTemplateRequestBody.
        :type template_description: str
        """
        self._template_description = template_description

    @property
    def policies(self):
        r"""Gets the policies of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板策略列表 **约束限制**： 列表长度1到1000。 

        :return: The policies of this UpdateAlarmTemplateRequestBody.
        :rtype: list[:class:`huaweicloudsdkces.v2.UpdateAlarmTemplatePolicies`]
        """
        return self._policies

    @policies.setter
    def policies(self, policies):
        r"""Sets the policies of this UpdateAlarmTemplateRequestBody.

        **参数解释**： 告警模板策略列表 **约束限制**： 列表长度1到1000。 

        :param policies: The policies of this UpdateAlarmTemplateRequestBody.
        :type policies: list[:class:`huaweicloudsdkces.v2.UpdateAlarmTemplatePolicies`]
        """
        self._policies = policies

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
        if not isinstance(other, UpdateAlarmTemplateRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
