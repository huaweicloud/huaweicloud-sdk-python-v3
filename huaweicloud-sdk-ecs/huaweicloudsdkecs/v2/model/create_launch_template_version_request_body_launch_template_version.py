# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'template_data': 'TemplateData',
        'version_description': 'str'
    }

    attribute_map = {
        'template_data': 'template_data',
        'version_description': 'version_description'
    }

    def __init__(self, template_data=None, version_description=None):
        r"""CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion

        The model defined in huaweicloud sdk

        :param template_data: 
        :type template_data: :class:`huaweicloudsdkecs.v2.TemplateData`
        :param version_description: 版本描述
        :type version_description: str
        """
        
        

        self._template_data = None
        self._version_description = None
        self.discriminator = None

        if template_data is not None:
            self.template_data = template_data
        if version_description is not None:
            self.version_description = version_description

    @property
    def template_data(self):
        r"""Gets the template_data of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.

        :return: The template_data of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.
        :rtype: :class:`huaweicloudsdkecs.v2.TemplateData`
        """
        return self._template_data

    @template_data.setter
    def template_data(self, template_data):
        r"""Sets the template_data of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.

        :param template_data: The template_data of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.
        :type template_data: :class:`huaweicloudsdkecs.v2.TemplateData`
        """
        self._template_data = template_data

    @property
    def version_description(self):
        r"""Gets the version_description of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.

        版本描述

        :return: The version_description of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.
        :rtype: str
        """
        return self._version_description

    @version_description.setter
    def version_description(self, version_description):
        r"""Sets the version_description of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.

        版本描述

        :param version_description: The version_description of this CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion.
        :type version_description: str
        """
        self._version_description = version_description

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
        if not isinstance(other, CreateLaunchTemplateVersionRequestBodyLaunchTemplateVersion):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
