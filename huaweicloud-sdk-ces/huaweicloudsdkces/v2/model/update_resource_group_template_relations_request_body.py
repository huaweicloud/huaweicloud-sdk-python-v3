# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateResourceGroupTemplateRelationsRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'template_ids': 'list[str]',
        'inherit_notification': 'InheritNotification'
    }

    attribute_map = {
        'template_ids': 'template_ids',
        'inherit_notification': 'inherit_notification'
    }

    def __init__(self, template_ids=None, inherit_notification=None):
        r"""UpdateResourceGroupTemplateRelationsRequestBody

        The model defined in huaweicloud sdk

        :param template_ids: **参数解释**： 告警模板ID列表。 **约束限制**： 告警模板ID不超过100个。 &gt; 当告警模板ID列表为空或不传时，会解除资源分组关联的全部告警模板。 
        :type template_ids: list[str]
        :param inherit_notification: 
        :type inherit_notification: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        
        

        self._template_ids = None
        self._inherit_notification = None
        self.discriminator = None

        if template_ids is not None:
            self.template_ids = template_ids
        if inherit_notification is not None:
            self.inherit_notification = inherit_notification

    @property
    def template_ids(self):
        r"""Gets the template_ids of this UpdateResourceGroupTemplateRelationsRequestBody.

        **参数解释**： 告警模板ID列表。 **约束限制**： 告警模板ID不超过100个。 > 当告警模板ID列表为空或不传时，会解除资源分组关联的全部告警模板。 

        :return: The template_ids of this UpdateResourceGroupTemplateRelationsRequestBody.
        :rtype: list[str]
        """
        return self._template_ids

    @template_ids.setter
    def template_ids(self, template_ids):
        r"""Sets the template_ids of this UpdateResourceGroupTemplateRelationsRequestBody.

        **参数解释**： 告警模板ID列表。 **约束限制**： 告警模板ID不超过100个。 > 当告警模板ID列表为空或不传时，会解除资源分组关联的全部告警模板。 

        :param template_ids: The template_ids of this UpdateResourceGroupTemplateRelationsRequestBody.
        :type template_ids: list[str]
        """
        self._template_ids = template_ids

    @property
    def inherit_notification(self):
        r"""Gets the inherit_notification of this UpdateResourceGroupTemplateRelationsRequestBody.

        :return: The inherit_notification of this UpdateResourceGroupTemplateRelationsRequestBody.
        :rtype: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        return self._inherit_notification

    @inherit_notification.setter
    def inherit_notification(self, inherit_notification):
        r"""Sets the inherit_notification of this UpdateResourceGroupTemplateRelationsRequestBody.

        :param inherit_notification: The inherit_notification of this UpdateResourceGroupTemplateRelationsRequestBody.
        :type inherit_notification: :class:`huaweicloudsdkces.v2.InheritNotification`
        """
        self._inherit_notification = inherit_notification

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
        if not isinstance(other, UpdateResourceGroupTemplateRelationsRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
