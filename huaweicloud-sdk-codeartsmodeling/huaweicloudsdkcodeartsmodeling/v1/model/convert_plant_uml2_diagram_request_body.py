# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ConvertPlantUml2DiagramRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'plant_uml_code': 'str',
        'diagram_name': 'str',
        'package_uuid': 'str',
        'project_space_uuid': 'str',
        'version_uuid': 'str',
        'link_element_uuids': 'list[str]'
    }

    attribute_map = {
        'plant_uml_code': 'plant_uml_code',
        'diagram_name': 'diagram_name',
        'package_uuid': 'package_uuid',
        'project_space_uuid': 'project_space_uuid',
        'version_uuid': 'version_uuid',
        'link_element_uuids': 'link_element_uuids'
    }

    def __init__(self, plant_uml_code=None, diagram_name=None, package_uuid=None, project_space_uuid=None, version_uuid=None, link_element_uuids=None):
        r"""ConvertPlantUml2DiagramRequestBody

        The model defined in huaweicloud sdk

        :param plant_uml_code: plantuml代码
        :type plant_uml_code: str
        :param diagram_name: 图名称
        :type diagram_name: str
        :param package_uuid: 包UUID
        :type package_uuid: str
        :param project_space_uuid: 模型工程uuid
        :type project_space_uuid: str
        :param version_uuid: 版本分支uuid
        :type version_uuid: str
        :param link_element_uuids: 引用元素uuid列表
        :type link_element_uuids: list[str]
        """
        
        

        self._plant_uml_code = None
        self._diagram_name = None
        self._package_uuid = None
        self._project_space_uuid = None
        self._version_uuid = None
        self._link_element_uuids = None
        self.discriminator = None

        self.plant_uml_code = plant_uml_code
        if diagram_name is not None:
            self.diagram_name = diagram_name
        if package_uuid is not None:
            self.package_uuid = package_uuid
        self.project_space_uuid = project_space_uuid
        self.version_uuid = version_uuid
        if link_element_uuids is not None:
            self.link_element_uuids = link_element_uuids

    @property
    def plant_uml_code(self):
        r"""Gets the plant_uml_code of this ConvertPlantUml2DiagramRequestBody.

        plantuml代码

        :return: The plant_uml_code of this ConvertPlantUml2DiagramRequestBody.
        :rtype: str
        """
        return self._plant_uml_code

    @plant_uml_code.setter
    def plant_uml_code(self, plant_uml_code):
        r"""Sets the plant_uml_code of this ConvertPlantUml2DiagramRequestBody.

        plantuml代码

        :param plant_uml_code: The plant_uml_code of this ConvertPlantUml2DiagramRequestBody.
        :type plant_uml_code: str
        """
        self._plant_uml_code = plant_uml_code

    @property
    def diagram_name(self):
        r"""Gets the diagram_name of this ConvertPlantUml2DiagramRequestBody.

        图名称

        :return: The diagram_name of this ConvertPlantUml2DiagramRequestBody.
        :rtype: str
        """
        return self._diagram_name

    @diagram_name.setter
    def diagram_name(self, diagram_name):
        r"""Sets the diagram_name of this ConvertPlantUml2DiagramRequestBody.

        图名称

        :param diagram_name: The diagram_name of this ConvertPlantUml2DiagramRequestBody.
        :type diagram_name: str
        """
        self._diagram_name = diagram_name

    @property
    def package_uuid(self):
        r"""Gets the package_uuid of this ConvertPlantUml2DiagramRequestBody.

        包UUID

        :return: The package_uuid of this ConvertPlantUml2DiagramRequestBody.
        :rtype: str
        """
        return self._package_uuid

    @package_uuid.setter
    def package_uuid(self, package_uuid):
        r"""Sets the package_uuid of this ConvertPlantUml2DiagramRequestBody.

        包UUID

        :param package_uuid: The package_uuid of this ConvertPlantUml2DiagramRequestBody.
        :type package_uuid: str
        """
        self._package_uuid = package_uuid

    @property
    def project_space_uuid(self):
        r"""Gets the project_space_uuid of this ConvertPlantUml2DiagramRequestBody.

        模型工程uuid

        :return: The project_space_uuid of this ConvertPlantUml2DiagramRequestBody.
        :rtype: str
        """
        return self._project_space_uuid

    @project_space_uuid.setter
    def project_space_uuid(self, project_space_uuid):
        r"""Sets the project_space_uuid of this ConvertPlantUml2DiagramRequestBody.

        模型工程uuid

        :param project_space_uuid: The project_space_uuid of this ConvertPlantUml2DiagramRequestBody.
        :type project_space_uuid: str
        """
        self._project_space_uuid = project_space_uuid

    @property
    def version_uuid(self):
        r"""Gets the version_uuid of this ConvertPlantUml2DiagramRequestBody.

        版本分支uuid

        :return: The version_uuid of this ConvertPlantUml2DiagramRequestBody.
        :rtype: str
        """
        return self._version_uuid

    @version_uuid.setter
    def version_uuid(self, version_uuid):
        r"""Sets the version_uuid of this ConvertPlantUml2DiagramRequestBody.

        版本分支uuid

        :param version_uuid: The version_uuid of this ConvertPlantUml2DiagramRequestBody.
        :type version_uuid: str
        """
        self._version_uuid = version_uuid

    @property
    def link_element_uuids(self):
        r"""Gets the link_element_uuids of this ConvertPlantUml2DiagramRequestBody.

        引用元素uuid列表

        :return: The link_element_uuids of this ConvertPlantUml2DiagramRequestBody.
        :rtype: list[str]
        """
        return self._link_element_uuids

    @link_element_uuids.setter
    def link_element_uuids(self, link_element_uuids):
        r"""Sets the link_element_uuids of this ConvertPlantUml2DiagramRequestBody.

        引用元素uuid列表

        :param link_element_uuids: The link_element_uuids of this ConvertPlantUml2DiagramRequestBody.
        :type link_element_uuids: list[str]
        """
        self._link_element_uuids = link_element_uuids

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
        if not isinstance(other, ConvertPlantUml2DiagramRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
